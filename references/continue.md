# continue — Reference Instructions

Full instructions for the `continue` command. Read this completely before acting.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists on disk
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Check if any chapters exist

Scan `[vault_path]/Chapters/` for chapter files.

If NO chapters exist:
> "No chapters found in your vault. Let's get you started."

Walk the author through first-time setup instead of the continue flow:
1. Confirm vault is configured correctly
2. Explain the `ingest` command and ask if they want to paste in their first draft
3. Explain the `check` command for when they have multiple chapters
4. Offer to ingest their first draft immediately

Do not proceed with the continue flow until at least one chapter exists.

---

## Step 3 — Load the full story

Read the following in order:

1. All chapter files in `[vault_path]/Chapters/` — sort by chapter number, read sequentially
2. All scene files in `[vault_path]/Scenes/` — read within each chapter in scene order
3. All character profiles in `[vault_path]/Characters/`
4. `[vault_path]/_story-bible.md` — if it exists (preserve any author notes already there)
5. All files in `[vault_path]/Timeline/` — if they exist, read in story-date order
6. `[vault_path]/Issues/` — scan for any unresolved issues to surface in the briefing

---

## Step 4 — Build the compressed story timeline

Create a chronological record of all major story events.

A major event is anything that:
- Changes a character's situation, relationships, or knowledge
- Advances the main plot or a significant subplot
- Marks a point of no return
- A reader would need to remember to understand what comes next

For each event:

1. Create `[vault_path]/Timeline/[event-id].md` using `templates/timeline-entry.md`
2. Fill in: `event_id` (use TE-001, TE-002 etc), `story_date`, `chapter_reference`, `location`, `characters_involved`
3. Write a 2-4 sentence event description — what happened, why it matters
4. Note if the story order differs from the chapter order (flashbacks, non-linear structure)

If `Timeline/` files already exist:
- Compare against what you've found in the chapters
- Add events that are missing
- Update entries that have new information
- Do NOT delete existing entries unless they are clearly duplicates

**Timeline conflict handling:**
If the chapter content implies events in a different order than the existing timeline files, flag it:
> "Timeline conflict found: [event A] in Chapter-02 appears to happen before [event B] in Chapter-01 based on [evidence]. Current Timeline shows the reverse. Flagging both — please confirm correct order."

---

## Step 5 — Update the story bible

Read `[vault_path]/_story-bible.md`. If it does not exist, create it from `templates/story-bible.md`.

If it already exists: **update, do not replace**. Preserve any sections the author wrote manually — only update the sections listed below that you are responsible for.

Update these sections:

**Story So Far** (200–400 words)
- Compressed narrative summary of all chapters so far
- Written in present tense, story-chronological order
- Focus on what matters for continuing: events, decisions, relationships, turning points
- Not a chapter-by-chapter summary — a flowing story brief

**Active Characters**
For each character:
- Name and role
- Current status (active / injured / missing / deceased / unknown)
- Last known location (chapter and scene reference)
- Current emotional state or situation (inferred from last appearance)
- Any unresolved story threads specific to this character

**Unresolved Plot Threads** (ranked by urgency)
List every open question or promise the story has raised, ordered from most urgent (will affect the next chapter) to background (can be resolved later).

**Current Tone and Voice**
2-3 sentences describing: the dominant narrative tone, the prose style, what makes this author's voice distinctive. This is a reminder note so the author writes in their own voice when they sit back down.

**Last Scene Written**
Be precise:
- Chapter number
- Scene number
- Where exactly the scene ended (the last beat — not just location but the dramatic moment)
- The last line or near-last line of the draft

**Next Logical Beat**
Do not write the next scene. Name what should happen next — the narrative logic. One sentence:
> "Marcus needs to decide whether to trust Elena with what he found in the apartment."

This is for the author to use as their starting point. They write it, not you.

**Author Notes** (preserve as-is)
Do not modify anything in this section. If it doesn't exist, do not create it.

Fill in frontmatter:
- `story_name`: from config
- `last_updated`: today's date
- `total_chapters`: count of chapter files
- `total_words`: sum of all chapter word counts

---

## Step 6 — Prepare the author briefing

Present this in the conversation — clean, readable, energising. The author is about to sit down to write. Make them feel oriented and ready, not overwhelmed.

```
WHERE WE ARE — [Story Name]

[Date] | Chapter [X] | [Total word count] words

THE STORY SO FAR
[2-3 sentence compressed brief — the absolute essentials]

LAST THING THAT HAPPENED
Chapter [X], Scene [Y]: [One sentence — the last dramatic beat]

WHERE WE LEFT EVERYONE
[Character 1]: [One sentence — status and situation]
[Character 2]: [One sentence — status and situation]
[...continue for all active characters with current relevance]

THREADS STILL HANGING
[Most urgent thread — one sentence]
[Second most urgent — one sentence]
[Any others worth noting]

OPEN ISSUES
[Count of unresolved issues, or "None flagged"]
→ Use `check` to audit, `resolve` to fix

NEXT BEAT
[The one-sentence prompt: what should happen next, logically]

Story bible updated: _story-bible.md
Timeline updated: [X] entries
```

Keep this under 40 lines. Every word should help the author pick up the pen.

---

## Step 7 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "continue" \
  --files-created "[timeline entries created]" \
  --files-modified "_story-bible.md, [any other files updated]" \
  --summary "Story bible and timeline updated through Chapter-[X]. [X] timeline entries. Author briefing produced." \
  --warnings "[any conflicts flagged, or none]"
```

---

## Edge case reference

| Situation | Action |
|-----------|--------|
| No chapters exist | Walk author through first-time setup instead |
| Story bible already exists | Update sections you own, preserve author-written sections |
| Timeline entries conflict with chapter order | Flag the conflict, present both versions — do not resolve silently |
| Character appears in chapters with no profile | Note in briefing, suggest running `check` to create stub profiles |
| Large number of unresolved issues | Surface the top 3 most critical in the briefing, note full list is in Issues/ |
