# Checked Dwain refresh

Use the existing Sheets connector, same files, permissions and job boundaries. This supplements COMMON.md, the scheduled instructions and part files. No new job, cloud API, token, generated formulas or staging sheets. Part 3 alone owns the atomic Matchup pair. An audit never authorizes edits outside the owning part.

1. Perform the usual full-history fetch and check_snapshot release checks. Pin source_revision for all data. Use the tools here from checked_revision (current main), even if only routine files changed after the last build. Run from repo root with FETCH_HEAD unchanged. A changed pin, stale release, fallback, external source hold or inconsistent week cannot pass as fresh. Follow the existing fallback rules and notification policy.
2. Resolve titles and dimensions by sheetId. Use a private empty temporary directory per pass. Use bounded, row-major, UNFORMATTED_VALUE get_values or batch_get_values, including row 1 and the last row. For each owned destination capture these columns. Use the same set for Part 5 across all 17. Never sample from the tail or stop at a filter. Separately check physical extents, no trailing data and no blank A keys. Preserve rows 1–8, helpers, formulas, formats, notes and filter criteria.

   Part 1 — 777001 A:CF, 777002 A:X, 777003 A:I, 777005 A:E, 1249688735 A:B.

   Part 2 — 777004 A:AI, 777008 A:CB.

   Part 3 — 777006 A:DR, 777007 A:EE, 777009 A:O, 777010 A:N, 777011 A:K, 777012 A:AQ, 777013 A:Q.

   Part 4 — 1215298671 A:GZ (includes computed lookups), 761799644 A:BC. Also obtain four read-only captures of Dwain's source per part4.md. Label ManZone A:CB source1215298671 and RBEff A:BC source761799644. Capture FORMATTED_VALUE ManZone BU:CB and RBEff AV:AY from the same rows as display1215298671 and display761799644. Recheck source identity and row order. Only these approved display columns get display precision. Retain the replica check.

   Mug — 777014 A:P.
3. Route tool output to the capture helper. Saved file and inline JSON both work. When supported, select file output or use the connector's programmatic result directly. For large reads prefer one complete bounded result per tab, so the normal tool-result file is used. With inline reads use a quoted stdin heredoc with literal JSON for bounded chunks. Never guess or regenerate live values from CSV. With no automatic file, do not abandon verification. Save each complete response privately using its tool result, with no prose, then combine ordered files. No interactive approval or user copy step. Reject truncated output. Split by rows at exact boundaries when needed. Avoid any quota retry storm. Use the existing delay rule.

       python3 -B routine/dwain_capture.py "$passdir" 777007 file1 file2
       python3 -B routine/dwain_capture.py "$passdir" 777014 - <<'SHEETS_JSON'
       <exact inline JSON from this read>
       SHEETS_JSON

   Use one label per destination sheetId. Never mix tabs in a capture. Source sheets are read-only. Use complete values arrays or the original connector envelopes. Do not use formatted reads of the entire workbook.
4. Run the following using the current part number (mug for Mug Looks). Check every owner-specific requirement in addition to the Python result.

       python3 -B routine/dwain17.py "$part" "$source_revision" "$passdir"

   Exit 2 reports differences or incomplete data. For same-ID Part 1 or Part 3 add --plan "$private_new_path" to create a narrow Sheets request body. Part 1 covers only its five ranges. Part 3 emits only Rushing repairs. Inspect failures, changes, revision, IDs and typed spans before using it. Never estimate size from a displayed rounding difference. No requests on a failed preflight. Read raw user-entered target values, formula and validation metadata and check for drift before writing. A target formula, validation conflict, concurrent edit or changed source stops the write. Use the existing one-batch Part 1 gate and connector. Do not send unfinished prefixes. Preserve the normal rollover procedure on ID/shape changes. Other changes use the existing owned writes. Never clear first. Preserve the paired staging guard.
5. Start a new capture after writes and recompute. For a residual mismatch after a confirmed response, replan once from the new live evidence over the same approved ranges. Never replay a prior batch. Recheck all rows, including interior Rushing rows. On uncertain transport read back first. Part 5 must run a fresh independent read after tidy, including source exports, all 125 Receiving lookups per player, filter extents and conditional rules, helper cells, both format checks and both Matchup tabs. No Part 5 data writes. Retain existing checks for formula headers and DEF Cov Averages C:Y. Require 17 matches, no failed or missing reads, no derived differences, no residual format or structural failures, and unchanged release pin. Report true counts, changed vs unchanged, time and source. Otherwise report NOT COMPLETE, list affected ranges and use the existing failure notification. Clean temporary capture files after reporting.
