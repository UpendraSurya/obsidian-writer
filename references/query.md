# query — Reference Instructions

Full instructions for the `query` command. Read this completely before acting.

---

## Purpose

The query command answers a specific factual question about the story by searching all scene, chapter, character, and timeline files. It is faster than `check` when the author needs one answer quickly, not a full audit.

Examples of valid queries:
- "Where was Yusuf when he first met Carme?"
- "What colour is Marcus's jacket?"
- "Has anyone mentioned the coast road since Chapter-01?"
- "When did Elena find out about the letter?"
- "List every scene Dara and Mick are in together"

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Parse the query

Identify:
- **Subject**: what or who is being asked about
- **Type**: factual location | character detail | event | first/last occurrence | list of occurrences | relationship | timeline
- **Scope**: specific chapter/scene, or full story

If the query is ambiguous, restate your interpretation before searching:
> "Searching for: every scene where Dara and Mick appear together across all chapters."

---

## Step 3 — Determine which files to search

| Query type | Files to search |
|------------|----------------|
| Character detail (appearance, trait) | Characters/[Name].md first, then all Scenes/ |
| Event or plot fact | All Scenes/ in chapter order, then _story-bible.md |
| First occurrence of something | All Scenes/ in chapter order — stop at first match |
| List of all occurrences | All Scenes/ across all chapters |
| Timeline / when did X happen | Timeline/ files first, then Scenes/ |
| Relationship between characters | Characters/ profiles + Scenes/ where both appear |

Always read the relevant character profiles before scanning scenes — they may contain the answer directly.

---

## Step 4 — Search systematically

Read files in chapter order (Chapter-01 → Chapter-02 etc), scene order within each chapter.

For each file:
- Note any content that relates to the query
- Record: file path, chapter, scene number, the relevant passage (quote it exactly — do not paraphrase)

Do not stop at the first result unless the query asks for "first occurrence". Always scan all relevant files so the answer is complete.

---

## Step 5 — Handle no results

If nothing is found after searching all relevant files:
> "No mention of [subject] found across [count] chapters and [count] scenes. Either this hasn't been introduced yet, or it was not captured during ingest."

Suggest next action:
- If the author believes it exists: suggest re-running `ingest` on the relevant chapter in case it was missed
- If it doesn't exist yet: "This may be something you haven't written yet — it could be added via `resolve` or your next chapter."

---

## Step 6 — Format the answer

**For a single factual answer:**
```
QUERY: [restated query]

ANSWER
[Direct answer in 1-3 sentences]

SOURCE
Chapter-XX, Scene-YY: "[exact quote from text]"
```

**For a list of occurrences:**
```
QUERY: [restated query]

RESULTS — [count] occurrences found

1. Chapter-XX, Scene-YY
   "[exact quote]"

2. Chapter-XX, Scene-YY
   "[exact quote]"
[...continue]

PATTERN NOTE (optional)
[If a pattern is visible across the occurrences, name it in 1-2 sentences]
```

**For a character detail:**
```
QUERY: [restated query]

FROM CHARACTER PROFILE (Characters/[Name].md)
[Relevant field content]

CONFIRMED IN TEXT
Chapter-XX, Scene-YY: "[exact quote]"

INCONSISTENCIES (if any)
[If the profile and the text don't match — cite both and flag it]
```

---

## Step 7 — Flag inconsistencies found during search

If during the search you notice a continuity issue that wasn't the subject of the query — mention it briefly:
> "Side note: while searching, I noticed [brief description]. This hasn't been filed as an issue yet — run `check` or `resolve` to address it."

Do not derail the query answer. Keep it as a footnote.

---

## Step 8 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "query" \
  --files-created "none" \
  --files-modified "none" \
  --summary "Query: '[question]'. Answer found in [count] location(s). [Any inconsistencies noticed as side note.]" \
  --warnings "[inconsistencies found, or none]" \
  --vault-path "[vault_path]"
```

---

## Edge cases

| Situation | Action |
|-----------|--------|
| Query is vague ("what happened with the map?") | List all map-related passages chronologically |
| Query spans multiple characters | Search each character's profile, then cross-reference scenes |
| Answer exists in story bible but not in scenes | Return story bible answer, note it may need scene-level verification |
| Query asks about something in the future ("what will happen to X") | Clarify: this command answers what has been written, not speculation |
| Very long result set (10+ occurrences) | Group by chapter, summarise pattern, offer to show full list |
