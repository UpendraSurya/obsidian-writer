# check — Reference Instructions

Full instructions for the `check` command. Read this completely before acting.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and the folder exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Load the full story

Read the following in order:

1. All chapter files in `[vault_path]/Chapters/` — sort by chapter number, read in order
2. All scene files in `[vault_path]/Scenes/` — for cross-referencing
3. All character profiles in `[vault_path]/Characters/` — every `.md` file except `_index.md`
4. `[vault_path]/_story-bible.md` — if it exists
5. All files in `[vault_path]/Timeline/` — if they exist
6. Existing issues files in `[vault_path]/Issues/` — so you don't duplicate flags already recorded

If only 1 chapter exists: run the check anyway, but note in the output:
> "Only one chapter available. Patterns such as pacing consistency and long-arc continuity cannot be fully assessed yet. Running a single-chapter audit."

---

## Step 3 — Character consistency audit

For each named character who appears across multiple chapters or scenes:

- Compare every instance of their physical description across all scenes
- Compare their speech patterns and vocabulary — do they sound consistent?
- Compare their behaviour and decisions against their stated profile (motivations, personality)
- Check their relationships — do they treat other characters consistently?
- Check whether their knowledge is consistent — do they know things before they could logically know them?

Flag any deviation with:
- The chapter and scene where the inconsistency appears
- What the profile says vs what the text shows
- Severity: low (minor variation, possibly stylistic) / medium (noticeable inconsistency) / high (contradicts established fact) / critical (breaks the story)

If a character appears in chapters who has no profile in `Characters/`:
- Create a stub profile for them using `templates/character-profile.md`
- Fill in what can be inferred from the text
- Flag to author: "Character '[Name]' appeared but has no profile. Created a stub — please review and complete."

---

## Step 4 — Timeline consistency audit

Build a working timeline from all chapter and scene content:

- List every event with its stated or implied time reference
- Check that events happen in a logical sequence
- Flag any cases where:
  - A character is in two places at the same time
  - An event is referenced before it logically could have occurred
  - Time references contradict each other (e.g. "three days later" but the timeline implies two weeks)
  - A character dies or is injured and then appears fine without explanation

When a contradiction is found, cite both references exactly:
> "Chapter-02, Scene-01 states [X]. Chapter-04, Scene-03 states [Y]. These appear to contradict each other."

Do NOT guess which version is correct. Present both to the author.

---

## Step 5 — Location logic audit

- Track where each character is at each scene
- Check that movement between locations is plausible given time references
- Flag impossible travel (character in London in Scene 1, New York in Scene 2 with no time gap)
- Flag locations that are described inconsistently across scenes

---

## Step 6 — Unresolved plot threads audit

Scan all chapters for:
- Questions raised explicitly (a character asks something, a mystery is introduced)
- Objects or items introduced and never mentioned again
- Characters introduced and then dropped
- Promises made to the reader (foreshadowing, hooks) that are not paid off

List each unresolved thread with:
- Where it was introduced (chapter, scene)
- What was promised or raised
- Whether it is likely intentional (building to a future chapter) or accidentally dropped

---

## Step 7 — Pacing audit

For each chapter, assess:
- Does the chapter's pace match its narrative function? (Action chapters should move fast; emotional chapters can breathe)
- Are there chapters that drag — too much description, too many repetitive beats?
- Are there chapters that rush — important moments glossed over, emotional beats undercut?

Flag specifically:
> "Chapter-03 spends 800 words on a breakfast scene that doesn't advance plot or character. Consider trimming."
> "Chapter-05 covers a major revelation in 2 paragraphs. This moment likely needs more space."

---

## Step 8 — Reader engagement audit

Read as a reader, not an editor. For each chapter:
- Where does curiosity peak? (Mark as a strength)
- Where does engagement drop? (Flag with chapter and scene reference)
- What questions does the reader have after each chapter? Are they the right questions?
- Does each chapter end with sufficient forward pull?

---

## Step 9 — Scene ratings

For every scene across all chapters, produce a rating on 4 dimensions (1–5 each):

| Dimension            | What it measures |
|----------------------|------------------|
| Tension              | Is there meaningful conflict, pressure, or uncertainty driving the scene? |
| Clarity              | Is it clear what is happening, who is there, and what is at stake? |
| Pacing               | Does the scene move at the right speed for its purpose? |
| Character consistency| Do all characters behave in ways consistent with their profiles? |

Record scene ratings in a table format. Low scores (1–2) should include a one-line note explaining why.

---

## Step 10 — Save findings

**Consistency and continuity issues:**
Save to `[vault_path]/Issues/consistency-issues.md`

If the file already exists, append new issues. Do not overwrite existing unresolved issues.

For each issue, use `templates/issue-report.md` format:
- Fill in `issue_id` (use format: `CI-001`, `CI-002` etc, continuing from last existing ID)
- `issue_type`: consistency | timeline | location | character | plot-thread
- `severity`: low | medium | high | critical
- Cite chapter and scene references precisely

**Scene-level issues:**
Save to `[vault_path]/Issues/scene-issues.md`

Use same template, IDs as `SI-001`, `SI-002` etc.

---

## Step 11 — Story health score

Calculate an overall score from these components:

| Component                    | Weight |
|------------------------------|--------|
| Character consistency        | 25%    |
| Timeline / location logic    | 20%    |
| Pacing                       | 20%    |
| Unresolved plot threads      | 15%    |
| Reader engagement            | 20%    |

Score each component 1–10. Multiply by weight. Sum for total out of 10.

Show the breakdown clearly. Explain each component score in 1-2 sentences.

---

## Step 12 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "check" \
  --files-created "[issues files created or updated]" \
  --files-modified "[any files modified]" \
  --summary "Full story audit complete. [X] chapters reviewed. [X] consistency issues found. [X] plot threads unresolved. Story health score: [score]/10." \
  --warnings "[critical issues if any, or none]"
```

---

## Step 13 — Summary output to author

```
STORY CHECK COMPLETE

Chapters audited: [count]
Characters reviewed: [count]

Story Health Score: [X]/10
  Character consistency:  [X]/10
  Timeline logic:         [X]/10
  Pacing:                 [X]/10
  Plot threads:           [X]/10
  Reader engagement:      [X]/10

Issues found:
  Critical: [count]
  High:     [count]
  Medium:   [count]
  Low:      [count]

Saved to:
  Issues/consistency-issues.md
  Issues/scene-issues.md

To fix issues: use the `resolve` command
```

---

## Edge case reference

| Situation | Action |
|-----------|--------|
| Only 1 chapter exists | Run check, note that multi-chapter patterns can't be assessed |
| Character in chapters with no profile | Create stub profile, flag to author |
| Contradiction between two chapters | Cite both exactly, do not guess which is correct |
| Issues file already has entries | Append — never overwrite existing unresolved issues |
| All issues already resolved | Note "No new issues found" in log |
