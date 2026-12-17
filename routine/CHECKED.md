# Checked Dwain refresh

Use the existing Sheets connector, same files, permissions and job boundaries. This supplements COMMON.md, the scheduled instructions and part files. No new job, cloud API, token, generated formulas or staging sheets. Part 3 alone owns the atomic Matchup pair. An audit never authorizes edits outside the owning part.

1. Perform the usual full-history fetch and check_snapshot release checks. Pin source_revision for all data. Use the tools here from checked_revision (current main), even if only routine files changed after the last build. Run from repo root with FETCH_HEAD unchanged. A changed pin, stale release, fallback, external source hold or inconsistent week cannot pass as fresh. Follow the existing fallback rules and notification policy.
2. Resolve titles and dimensions by sheetId. Use a private empty temporary directory per pass. **Primary route for the Google-Sheets connector** — use get_spreadsheet with bounded ranges and grid data, including row 1 and the last row. The effectiveValue field is the unformatted read. Do not stop because get_values lacks valueRenderOption. Do not compare rounded get_values text. Read the exact columns below. For each owned destination capture these columns. Use the same set for Part 5 across all 17. Never sample from the tail or stop at a filter. Separately check physical extents, no trailing data and no blank A keys. Preserve rows 1–8, helpers, formulas, formats, notes and filter criteria.

   Part 1 — 777001 A:CF, 777002 A:X, 777003 A:I, 777005 A:E, 1249688735 A:B.

   Part 2 — 777004 A:AI, 777008 A:CB.

   Part 3 — 777006 A:DR, 777007 A:EE, 777009 A:O, 777010 A:N, 777011 A:K, 777012 A:AQ, 777013 A:Q.

   Part 4 — 1215298671 A:GZ (includes computed lookups), 761799644 A:BC. Also obtain four read-only captures of Dwain's source per part4.md. Label ManZone A:CB source1215298671 and RBEff A:BC source761799644. Capture FORMATTED_VALUE ManZone BU:CB and RBEff AV:AY from the same rows as display1215298671 and display761799644. Recheck source identity and row order. Only these approved display columns get display precision. Retain the replica check.

   Mug — 777014 A:P.
3. Load get_spreadsheet using ToolSearch if needed. Request spreadsheetId, sheets.properties.sheetId, sheets.properties.title, sheets.data.startRow, sheets.data.startColumn, sheets.data.rowData.values.effectiveValue, sheets.data.rowData.values.userEnteredValue and sheets.data.rowData.values.formattedValue. Use the connector's supported field-mask syntax. Include grid data. All ranges start in column A. For the two source exports use A:CB and A:BC, respectively. The helper extracts separate raw and displayed captures from each source cell. No destination rounding is allowed.

   Use the actual persisted tool-result paths. Combine small ranges in one bounded request for the same book and part when supported so the complete grid is saved. Include needed physical format fields for the Part 5 checks. Chunk large responses by consecutive row ranges. Never invent, retype long grids, or substitute CSV for live readings. For short inline results pass literal connector JSON via quoted stdin (-) or a private file. Never use a truncated response. An individual get_values without an unformatted option is insufficient. Use the grid route that succeeded in Parts 1 and 3.

       python3 -B "$D/routine/test_dwain_grid.py"
       python3 -B "$D/routine/dwain_grid.py" "$part" "$passdir" path1 path2 ...

   Run once with all saved grid responses, including source responses in Parts 4 and 5, or separately for each complete tab in the same private directory. A label cannot be overwritten. For Part 5 require 21 labels, including 17 destinations. Missing fields, overlaps, gaps or errors must be resolved by fresh bounded reads. For a truly unformatted values API, dwain_capture.py remains available with the labels in step 2.

   The grid reader separates fully blank trailing data rows from populated rows and reports these tails. Do not skip them. Check physical rowCount and keys independently against the source and read every cell in the trailing range, including notes, validation, values and formulas. Part 5 only may perform the guarded trailing trim per step 12a after the populated data all match. Never delete any interior row or protected content. Re-read the trimmed grid and confirm unchanged keys, populated values, formats, filter extents and exact physical counts. Never treat the data comparator alone as evidence of tidy completion.

4. Run the following using the current part number (mug for Mug Looks). Check every owner-specific requirement in addition to the Python result.

       python3 -B "$D/routine/dwain17.py" "$part" "$source_revision" "$passdir"

   Exit 2 reports differences or incomplete data. For same-ID Part 1 or Part 3 add --plan "$private_new_path" to create a narrow Sheets request body. Part 1 covers only its five ranges. Part 3 emits only Rushing repairs. Inspect failures, changes, revision, IDs and typed spans before using it. Never estimate size from a displayed rounding difference. No requests on a failed preflight. Read raw user-entered target values, formula and validation metadata and check for drift before writing. A target formula, validation conflict, concurrent edit or changed source stops the write. Use the existing one-batch Part 1 gate and connector. Do not send unfinished prefixes. Preserve the normal rollover procedure on ID/shape changes. Other changes use the existing owned writes. Never clear first. Preserve the paired staging guard.
5. Start a new capture after writes and recompute. For a residual mismatch after a confirmed response, replan once from the new live evidence over the same approved ranges. Never replay a prior batch. Recheck all rows, including interior Rushing rows. On uncertain transport read back first. Part 5 must run a fresh independent read after tidy, including source exports, all 125 Receiving lookups per player, filter extents and conditional rules, helper cells, both format checks and both Matchup tabs. No Part 5 data writes. Retain existing checks for formula headers and DEF Cov Averages C:Y. Require 17 matches, no failed or missing reads, no derived differences, no residual format or structural failures, and unchanged release pin. Report true counts, changed vs unchanged, time and source. Otherwise report NOT COMPLETE, list affected ranges and use the existing failure notification. Clean temporary capture files after reporting.
