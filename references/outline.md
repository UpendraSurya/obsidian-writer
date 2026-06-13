# outline — Reference Instructions

Full instructions for the `outline` command. Read this completely before acting.

---

## Purpose

The outline command generates or updates a master story outline from everything ingested so far. It gives the author a bird's-eye view of the shape of the story — what each chapter does, how it connects, and what arc is emerging.

Two modes:
- **Generate**: create a new outline from ingested chapters (no prior outline exists)
- **Update**: refresh an existing outline with new chapters, flag what has changed

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Check for existing outline

Look for `[vault_path]/Outline.md`.

- If it exists: **Update mode** — read it first, then read all chapters, identify what's new since last outline, update the file
- If it does not exist: **Generate mode** — read all chapters and build fresh

---

## Step 3 — Read all chapters and scenes

Read all chapter files in order. For each chapter, note:
- What happens (events)
- What changes (character state, relationships, knowledge)
- What the chapter's narrative function is (introduction / escalation / reversal / resolution / transition)
- Where the chapter starts and ends emotionally
- The chapter's strongest moment
- Open questions the chapter raises for the reader

---

## Step 4 — Identify the story structure

After reading all chapters, identify the emerging structure:

**Act shape** — where does the story appear to be in a three-act or five-act structure?
- Act 1 (setup): introducing world, characters, central tension
- Act 1 turning point: the disruption that commits the protagonist
- Act 2 (confrontation): complications, escalation, cost
- Midpoint: a shift that raises the stakes
- Act 2 turning point: the crisis / all-is-lost moment
- Act 3 (resolution): response to crisis, climax, aftermath

Note: only identify structure elements that are clearly present. Do not fabricate structure that hasn't been written yet.

**Story spine** — what is the single sentence that describes the story's core movement?
> "[Protagonist] wants [thing], but [obstacle], so [they do X], until [turning point], and finally [outcome so far]."

Fill in only what has been established. Leave unknowns blank.

---

## Step 5 — Build the outline

For each chapter, one entry:

```
Chapter-XX — [Title if exists]
Function: [introduction | escalation | reversal | resolution | transition]
Core event: [one sentence — what happens]
Character change: [what shifts for the protagonist or key character]
Strongest moment: [the scene or beat that does the most work]
Opens: [questions this chapter raises]
Closes: [questions this chapter answers, if any]
```

---

## Step 6 — Identify shape issues

After building the entry-per-chapter outline, read it as a sequence and flag:

- **Consecutive same-function chapters**: Two escalation chapters in a row with no reversal or breathing room — flag
- **Missing transition**: Chapter ends in one place, next chapter starts somewhere else with no bridging — flag
- **Unbalanced act length**: Act 2 is 1 chapter, Act 1 is 8 chapters — flag
- **Unresolved openings**: Chapter opened a question, five chapters have passed, still unresolved, not flagged in Issues — flag
- **Momentum gaps**: Chapters where nothing changes for the protagonist — flag if more than one in sequence

These are observations, not instructions. Present them as things to consider, not errors to fix.

---

## Step 7 — Save the outline

Save to `[vault_path]/Outline.md`:

```markdown
---
story_name: "[story name]"
last_updated: "[today's date]"
chapters_covered: [count]
---

# Outline — [Story Name]

## Story Spine
[One-sentence story so far]

## Act Structure
[Current act position and what's present so far]

## Chapter Breakdown

[Chapter entries in order]

## Shape Notes
[Flagged observations about structure — not errors, observations]

## Author Notes
<!-- This section belongs to the author — Claude will not modify it -->
```

If updating an existing outline:
- Replace chapters that have changed (re-ingested or revised)
- Add new chapters at the end
- Preserve the Author Notes section entirely
- Update `last_updated` and `chapters_covered`

---

## Step 8 — Present to author

Print the outline in the conversation as well — clean, readable, skimmable. The author should be able to read the chapter breakdown in under 2 minutes and see the shape of their story.

---

## Step 9 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "outline" \
  --files-created "[Outline.md if new]" \
  --files-modified "[Outline.md if updated]" \
  --summary "Outline [generated/updated] for [n] chapters. Act position: [current act]. [Any shape flags]." \
  --warnings "[shape flags if any, or none]" \
  --vault-path "[vault_path]"
```

---

## Edge cases

| Situation | Action |
|-----------|--------|
| Only 1 chapter | Generate outline for that chapter, note structure is too early to assess |
| Author has a pre-existing outline in Outline.md they wrote manually | Preserve it. Add a `## Generated Chapter Breakdown` section without overwriting their work |
| Non-linear story (flashbacks, multiple timelines) | Note this in the outline header. Build two sequences: story order and narrative order |
| Author asks "what should happen next" | Name the narrative logic (as in `continue`) — do not prescribe scenes |
