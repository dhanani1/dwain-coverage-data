import { readFileSync } from "node:fs";
import { join } from "node:path";

// Independent QB check for an authorized rankings export and pinned Matchup Forecast.
const TEAM_ALIASES = { ARZ: "ARI", BLT: "BAL", CLV: "CLE", HST: "HOU", LA: "LAR", SFO: "SF" };
const toTeam = (team) => {
  const code = String(team ?? "").trim().toUpperCase();
  return TEAM_ALIASES[code] ?? code;
};
const toPlayer = (name) => String(name ?? "")
  .normalize("NFKD")
  .replace(/\p{M}/gu, "")
  .trim()
  .toLowerCase()
  .replace(/\s+(jr\.?|sr\.?|ii|iii|iv|v)$/u, "")
  .replace(/[^\p{L}\p{N}]/gu, "");

function readCsv(text, required) {
  const rows = [];
  let row = [];
  let value = "";
  let quoted = false;
  const input = text.replace(/^\uFEFF/, "");

  for (let i = 0; i < input.length; i++) {
    const char = input[i];
    if (char === '"' && quoted && input[i + 1] === '"') {
      value += '"';
      i++;
    } else if (char === '"') {
      quoted = !quoted;
    } else if (!quoted && (char === "," || char === "\n")) {
      row.push(value.replace(/\r$/, ""));
      value = "";
      if (char === "\n") {
        rows.push(row);
        row = [];
      }
    } else {
      value += char;
    }
  }
  if (quoted) throw new Error("Unclosed quoted field");
  if (value || row.length) rows.push([...row, value.replace(/\r$/, "")]);

  const [header = [], ...records] = rows;
  const columns = header.map((name) => name.trim().toLowerCase());
  if (required.some((name) => !columns.includes(name))) {
    throw new Error("CSV requires these fields: " + required.join(", "));
  }
  return records.filter((cells) => cells.some((cell) => cell.trim())).map((cells) => {
    return Object.fromEntries(columns.map((name, i) => [name, String(cells[i] ?? "").trim()]));
  });
}

function collectRankings(text, week) {
  const out = new Map();
  const rows = readCsv(text, ["week", "rank", "name", "team", "position"]);
  for (const row of rows) {
    if (Number(row.week) !== week || row.position.toUpperCase() !== "QB") continue;
    const team = toTeam(row.team);
    const rank = Number(row.rank);
    if (!team || !toPlayer(row.name) || !Number.isInteger(rank) || rank < 1) {
      throw new Error("Invalid ranking row for " + team);
    }
    const previous = out.get(team);
    if (!previous || rank < previous.rank) {
      out.set(team, { name: row.name, rank, tied: false });
    } else if (rank === previous.rank) {
      out.set(team, { ...previous, tied: true });
    }
  }
  return out;
}

function parseTimestamp(value) {
  if (typeof value !== "string" || !/^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z$/.test(value)) {
    throw new Error("Use an explicit UTC timestamp: " + value);
  }
  const time = Date.parse(value);
  if (!Number.isFinite(time)) throw new Error("Invalid UTC timestamp: " + value);
  return time;
}

function collectDatedEvidence(receipt, week, offenses) {
  const out = new Map();
  if (receipt === undefined) return out;
  if (receipt.week !== week || !Array.isArray(receipt.starters)) {
    throw new Error("Starter evidence must match the requested NFL week");
  }
  const cutoff = parseTimestamp(receipt.cutoffUtc);
  for (const entry of receipt.starters) {
    const team = toTeam(entry.team);
    if (!offenses.has(team)) continue;
    const time = parseTimestamp(entry.observedAtUtc);
    if (time > cutoff) continue;
    if (!toPlayer(entry.name) || !["expected", "confirmed"].includes(entry.status) ||
        typeof entry.source !== "string" || !entry.source.trim()) {
      throw new Error("Incomplete dated starter evidence for " + team);
    }
    const previous = out.get(team);
    if (previous && time === previous.time && entry.status === previous.status &&
        toPlayer(previous.name) !== toPlayer(entry.name)) {
      throw new Error("Conflicting starter evidence for " + team + " at the same timestamp");
    }
    const isStronger = entry.status === "confirmed" && previous?.status === "expected";
    const isNewerAtSameStatus = entry.status === previous?.status && time > previous.time;
    if (!previous || isStronger || isNewerAtSameStatus) {
      out.set(team, { ...entry, time });
    }
  }
  return out;
}

function checkHandoff(meta, ranksCsv, forecastCsv, receipt) {
  const week = meta.opp_week;
  if (!Number.isInteger(week) || week < 1 || week > 22 ||
      !meta.forecast?.active || meta.forecast.week !== week) {
    throw new Error("The pinned source has no active forecast for its opponent week");
  }
  const forecast = new Map();
  for (const row of readCsv(forecastCsv, ["offense", "defense", "qb"])) {
    const team = toTeam(row.offense);
    const opponent = toTeam(row.defense);
    if (opponent === "BYE") continue;
    if (!team || !opponent || !toPlayer(row.qb)) throw new Error("Incomplete Matchup Forecast row");
    if (forecast.has(team)) throw new Error("Duplicate Matchup Forecast offense: " + team);
    forecast.set(team, row.qb);
  }
  if (!forecast.size) throw new Error("Matchup Forecast has no active games");
  const rankings = collectRankings(ranksCsv, week);
  const teams = new Set([...forecast.keys(), ...rankings.keys()]);
  const evidence = collectDatedEvidence(receipt, week, teams);

  const results = [];
  for (const team of teams) {
    const forecastStarter = forecast.get(team);
    const rank = rankings.get(team);
    const roster = evidence.get(team);
    const problems = [];
    if (!forecastStarter) problems.push("matchup starter missing");
    if (!rank) problems.push("rankings starter missing");
    if (rank?.tied) problems.push("rankings starter tied");
    if (rank && forecastStarter && toPlayer(rank.name) !== toPlayer(forecastStarter)) {
      problems.push("rankings and matchup starters differ");
    }
    if (roster && toPlayer(forecastStarter) !== toPlayer(roster.name)) {
      problems.push("matchup differs from dated starter evidence");
    }
    if (roster && (!rank || toPlayer(rank.name) !== toPlayer(roster.name))) {
      problems.push("rankings differ from dated starter evidence");
    }
    results.push({
      team,
      rankingsStarter: rank?.name ?? null,
      matchupStarter: forecastStarter ?? null,
      rosterStarter: roster?.name ?? null,
      rosterStatus: roster?.status ?? "unverified",
      rosterSource: roster?.source ?? null,
      problems,
    });
  }

  const disagreements = results.filter(({ problems }) => problems.length);
  return {
    week,
    scope: "Read-only comparison of the two boards and any dated roster evidence supplied.",
    forecastBuiltAtUtc: meta.forecast.built_at_utc ?? null,
    cutoffUtc: receipt?.cutoffUtc ?? null,
    teamCount: results.length,
    datedEvidenceCount: evidence.size,
    status: disagreements.length ? "NEEDS FIX" : "PASS for compared rows",
    disagreements,
    results,
  };
}

const [sourceDir, rankingsPath, evidencePath] = process.argv.slice(2);
if (!sourceDir || !rankingsPath) {
  throw new Error("Usage: node routine/check_starter_handoff.mjs PINNED_SOURCE_DIR RANKINGS.csv [EVIDENCE.json]");
}
const meta = JSON.parse(readFileSync(join(sourceDir, "meta.json"), "utf8"));
const rankings = readFileSync(rankingsPath, "utf8");
const matchup = readFileSync(join(sourceDir, "t2_matchup.csv"), "utf8");
// Evidence JSON uses week, cutoffUtc and starters. Each starter has team, name, status,
// observedAtUtc and source. Only verified roster observations belong in this input.
const evidence = evidencePath ? JSON.parse(readFileSync(evidencePath, "utf8")) : undefined;
const result = checkHandoff(meta, rankings, matchup, evidence);
console.log(JSON.stringify(result, null, 2));
if (result.disagreements.length) process.exitCode = 1;
