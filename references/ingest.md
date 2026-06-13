# ingest — Reference Instructions

Full instructions for the `ingest` command. Read this completely before acting.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists on disk
3. Confirm `story_name` and `author_name` are filled in
4. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Determine chapter number

- If the author specified a chapter number, use it
- If not: scan `[vault_path]/Chapters/` for existing files, use the next number in sequence
- If no chapters exist yet, start at 1
- Format using `chapter_naming` from config (default: `Chapter-01`, `Chapter-02` etc)
- If a file already exists for that chapter number — **do NOT overwrite**.
  Alert the author: "Chapter-XX already exists. Do you want to replace it, create a new version, or give this a different chapter number?"
  Wait for their response before proceeding.

---

## Step 3 — Accept the draft

The author will either:
- Paste the raw text directly into the conversation, or
- Provide a file path — read that file

If the draft appears to cut off mid-sentence or mid-scene, flag it:
> "This draft appears to end mid-scene. I'll process what you've given me and note it as potentially incomplete."

---

## Step 4 — Clean the draft

Fix ONLY the following:
- Spelling errors
- Punctuation errors (missing full stops, misplaced commas, unclosed quotes)
- Grammar errors (subject-verb disagreement, tense inconsistency within a sentence)
- Duplicate words (e.g. "the the")

**Do NOT change:**
- The author's word choices
- Sentence rhythm or structure
- Paragraph breaks
- Stylistic choices (fragments, unusual punctuation used deliberately, unconventional capitalisation)
- Dialogue patterns — even if they seem ungrammatical, they may be intentional characterisation

When in doubt — leave it as is and note it as a potential issue rather than changing it.

---

## Step 5 — Split into scenes

A scene break occurs when ANY of the following happens:
- Time jumps forward or backward (even implicitly)
- Location changes
- POV character changes
- A significant dramatic shift (confrontation ends, a revelation lands, a chapter of action transitions to aftermath)

Markers the author may use:
- Blank line with `***` or `---` or `#`
- Double blank line
- Section break symbol

If none of these markers exist:
- Use judgment based on the criteria above
- Note at the top of the writers log: "No explicit scene breaks found. Divided based on: [your reasoning]."

Number scenes sequentially within the chapter: Scene-01, Scene-02 etc.

---

## Step 6 — Create chapter file

Run:
```bash
python obsidian-writer/scripts/create-chapter.py [chapter_number]
```

This creates `[vault_path]/Chapters/Chapter-XX.md` and `[vault_path]/Scenes/Chapter-XX/`.

Fill in the chapter file using `templates/chapter.md`:
- `chapter_number`: the number
- `title`: if the author gave one; otherwise leave blank
- `date_ingested`: today's date
- `word_count`: count the words in the cleaned draft
- `status`: "draft"
- `scenes`: list of scene IDs (e.g. `[Chapter-01-Scene-01, Chapter-01-Scene-02]`)

Place the full cleaned chapter text in the body under the frontmatter.

---

## Step 7 — Create scene files

For each scene identified, create `[vault_path]/Scenes/Chapter-XX/Scene-YY.md` using `templates/scene.md`.

Fill in:
- `scene_id`: `Chapter-XX-Scene-YY`
- `chapter`: chapter number
- `scene_number`: scene number within chapter
- `location`: where the scene takes place (infer from content if not stated explicitly)
- `characters_present`: list every named character who appears
- `pov_character`: whose perspective the scene is from (or "omniscient" if unclear)
- `time_in_story`: any time reference in the text (e.g. "Tuesday morning", "Day 3", "unknown")
- `mood`: one or two words describing the dominant emotional tone

Body: paste the scene text under "Scene Content". Add any notes about continuity concerns under "Continuity Flags".

---

## Step 8 — Character extraction and management

Scan the full draft for every name that refers to a person, creature, or significant named entity.

For each name found:

**Check `[vault_path]/Characters/_index.md`:**

If the character is listed:
- Read their profile at `[vault_path]/Characters/[Name].md`
- Compare how they are described or behave in this chapter against their profile
- If anything contradicts the profile (physical description, personality, stated backstory, known relationships) — record it as a continuity flag in the scene file and add to `[vault_path]/Issues/consistency-issues.md`

If the character is NOT listed:
- Run: `python obsidian-writer/scripts/create-character.py "[Character Name]"`
- Note in your output: "New character found: [Name]. Created a stub profile at Characters/[Name].md — please fill in their details."

**Name variant detection:**
If you see a name that looks like it could be two spellings of the same character (e.g. "Jon" and "John", "Sarah" and "Sara"), flag it:
> "Found possible name variant: '[Name 1]' and '[Name 2]'. Are these the same character? Please confirm the canonical name."

Do not merge them silently.

---

## Step 9 — Write the writers log

Create `[vault_path]/Writers-Log/Chapter-XX-log.md` using `templates/writers-log.md`.

Fill in all sections:

**Overall Assessment** — 2-4 sentences. What is this chapter doing in the story? Does it achieve its purpose?

**What Worked Well** — Be specific. Name the scene, the moment, the line. "The dialogue in Scene 2 between X and Y reveals character without exposition" is useful. "The writing was good" is not.

**What Needs Improvement** — Be specific. Name the scene and the issue. Suggest a direction without rewriting. "Scene 3 tells us how Marcus feels rather than showing his reaction — consider extending the moment where he reads the letter."

**Scene-by-Scene Notes** — One paragraph per scene covering: purpose, what landed, what didn't, continuity flags.

**Rating** — Use `rating_style` from config:
- `numeric`: give a score X/10
- `descriptive`: give one of: Excellent / Good / Needs Work / Poor

**Rating Reasoning** — 3-5 sentences explaining exactly why this score. Reference specific moments.

**Warnings Raised** — List every flag, inconsistency, or question raised during ingestion.

---

## Step 10 — Log the operation

Run:
```bash
python obsidian-writer/scripts/log-operation.py \
  --command "ingest" \
  --files-created "[comma-separated list of all files created]" \
  --files-modified "[any files modified, or none]" \
  --summary "Ingested Chapter-XX ([word count] words). [X] scenes. [X] new characters found. [Any notable issues in one sentence.]" \
  --warnings "[list any warnings, or none]"
```

---

## Step 11 — Summary output to author

Print a clean summary in the conversation:

```
INGEST COMPLETE — Chapter-XX

Words: [count]
Scenes: [count]
New characters: [list or none]

Warnings:
- [list any flags or "None"]

Writers Log: Writers-Log/Chapter-XX-log.md
Rating: [score]

Next suggested command: check (to audit story consistency)
```

---

## Edge case reference

| Situation | Action |
|-----------|--------|
| No scene breaks in draft | Split by judgment, log assumptions in writers log |
| Two spellings of same name | Flag both, ask author for canonical name — do not merge |
| Chapter number not specified | Use next available number, confirm with author |
| Draft cuts off mid-scene | Process what exists, note "Chapter appears incomplete" in warnings |
| Chapter file already exists | Stop. Alert author. Wait for instruction before proceeding. |
| Character appears but no name | Note as "unnamed character in Scene-XX" in continuity flags |
