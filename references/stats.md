# stats — Reference Instructions

Full instructions for the `stats` command. Read this completely before acting.

---

## Purpose

The stats command gives the author a clear numbers picture of their manuscript: word counts, chapter lengths, scene structure, pacing curve, and writing velocity. Numbers a writer actually uses.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Run the stats script

```bash
python obsidian-writer/scripts/story-stats.py --vault-path [vault_path]
```

This script outputs all raw numbers. Proceed with Step 3 to interpret them.

---

## Step 3 — Collect chapter and scene data

For each chapter file in `[vault_path]/Chapters/` (in chapter order):

Collect:
- Chapter number and title
- Word count of chapter body (excluding frontmatter)
- Number of scenes (count Scene files in `Scenes/Chapter-XX/`)
- Date ingested (from frontmatter)
- Status (draft / revised / final)

For each scene:
- Word count of scene body (excluding frontmatter)
- Characters present (from frontmatter)
- POV character

---

## Step 4 — Calculate totals and averages

| Metric | How to calculate |
|--------|-----------------|
| Total word count | Sum of all chapter word counts |
| Average chapter length | Total words ÷ number of chapters |
| Longest chapter | Max word count + chapter name |
| Shortest chapter | Min word count + chapter name |
| Total scenes | Sum of all scene counts |
| Average scenes per chapter | Total scenes ÷ chapters |
| Average scene length | Total words ÷ total scenes |
| Unique characters | Count distinct names across all scenes' `characters_present` fields |
| POV distribution | Count scenes per POV character |
| Draft completion | Count chapters by status (draft / revised / final) |

---

## Step 5 — Build the pacing curve

List chapters in order with their word counts. Annotate:
- Chapters significantly above average (>150% of average) — flag as potentially heavy
- Chapters significantly below average (<50% of average) — flag as potentially light
- Longest chapter in sequence
- Shortest chapter in sequence

A healthy pacing curve is not flat — variation is expected. Flag only extreme outliers.

---

## Step 6 — Estimate reading time

Use 250 words per minute (average adult reading speed for fiction).

Report:
- Total reading time (minutes, then hours/minutes if over 60)
- Average chapter reading time
- Estimated final novel length if current pace continues (only if 3+ chapters exist):
  - If author is writing a typical novel structure (assume 25-30 chapters unless story bible says otherwise)
  - Project total words: average chapter length × estimated remaining chapters
  - Project total reading time

---

## Step 7 — POV and character load analysis

From scene frontmatter `pov_character` and `characters_present` fields:

- Which character drives the most scenes (POV count)?
- Are there chapters where a main character is absent entirely? Flag if so.
- Which characters appear together most frequently? (Top 3 pairings)
- Are there characters who appear in only one scene so far? Flag as potentially underdeveloped.

---

## Step 8 — Writing velocity (if dates available)

If multiple chapters have different `date_ingested` values:

- Calculate days between first and most recent ingest
- Words written per day (total words ÷ days elapsed)
- At current velocity, estimated days to reach 80,000 words (standard novel)

If all chapters share the same date (ingested in one session): skip velocity, note "insufficient date range for velocity calculation."

---

## Step 9 — Output format

```
STORY STATS — [Story Name]
Generated: [today's date]
===============================

MANUSCRIPT
  Total words:          [n]
  Total chapters:       [n]
  Total scenes:         [n]
  Reading time:         [Xh Ym]
  Status breakdown:     [n draft | n revised | n final]

CHAPTER BREAKDOWN
  Chapter  Words   Scenes  Status
  -------  -----   ------  ------
  Ch-01    [n]     [n]     draft
  Ch-02    [n]     [n]     draft
  [...]

  Longest:   Chapter-XX ([n] words)
  Shortest:  Chapter-XX ([n] words)
  Average:   [n] words/chapter

PACING FLAGS
  [Heavy chapters] Chapter-XX ([n] words — [X]% above average)
  [Light chapters] Chapter-XX ([n] words — [X]% below average)
  [None] if no outliers

SCENE STRUCTURE
  Total scenes:         [n]
  Avg per chapter:      [n]
  Avg scene length:     [n] words

POV DISTRIBUTION
  [Character]:  [n] scenes ([X]%)
  [Character]:  [n] scenes ([X]%)

CHARACTER LOAD
  Unique characters:    [n]
  Most active:          [name] ([n] scenes)
  Possible underdevelopment: [names appearing once, if any]

PROJECTION (if 3+ chapters)
  Current pace:         [n] words/chapter avg
  At 25 chapters:       ~[n] words ([Xh] reading time)
  At 30 chapters:       ~[n] words ([Xh] reading time)

WRITING VELOCITY (if available)
  Days writing:         [n]
  Words/day:            [n]
  Est. days to 80k:     [n]
```

---

## Step 10 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "stats" \
  --files-created "none" \
  --files-modified "none" \
  --summary "Stats generated. [n] chapters, [n] words total, [n] scenes. [Any pacing flags]." \
  --warnings "[pacing flags if any, or none]" \
  --vault-path "[vault_path]"
```

---

## Edge cases

| Situation | Action |
|-----------|--------|
| Only 1 chapter | Run stats, skip projection and velocity |
| Word count field in frontmatter is empty | Count words in file body directly |
| Some chapters have no scenes yet | Note "no scenes ingested" for that chapter |
| POV character field is blank in some scenes | Group as "POV unspecified" |
| Story bible has a target word count | Use that for projection instead of 80,000 |
