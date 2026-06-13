# dialogue — Reference Instructions

Full instructions for the `dialogue` command. Read this completely before acting.

---

## Purpose

The dialogue command extracts all spoken lines for one or more characters across the full manuscript and analyses their voice for consistency, distinctiveness, and authenticity. Faster and more targeted than `check` for voice auditing.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Identify target character(s)

The author will either:
- Name a specific character: "dialogue Yusuf"
- Ask for all characters: "dialogue all"
- Ask for a comparison: "dialogue Yusuf Carme"

If no character is named, ask: "Which character's dialogue do you want to review? Or say 'all' for everyone."

---

## Step 3 — Extract all dialogue lines

Read all scene files in chapter order. For each scene, extract every line of dialogue spoken by the target character(s).

Format each extracted line as:
```
Chapter-XX, Scene-YY: "[exact quoted line]"
```

Include:
- Direct speech (anything in quotation marks attributed to the character)
- Internal monologue if formatted as dialogue in the text (author-specific, use judgment)

Exclude:
- Narration about what the character said (e.g., "she told him she was leaving" — not a quote)
- Stage directions or action beats between dialogue

---

## Step 4 — Read character profile

Read `[vault_path]/Characters/[Name].md` for the target character.

Note:
- Any speech patterns noted in Personality section
- Any vocabulary or tone descriptions
- Any inconsistencies already flagged in the profile

---

## Step 5 — Analyse voice

After extracting all lines, read them as a sequence. Assess:

**Vocabulary register**
- Formal or informal?
- Long sentences or short?
- Does the character use filler words, contractions, fragments?
- Any characteristic phrases or word choices that repeat?

**Distinctiveness**
- Could these lines belong to any character, or does this voice feel specific?
- Compare to other characters' dialogue if extraction was multi-character: do they sound distinct?

**Consistency across chapters**
- Does the voice stay consistent from early chapters to recent ones?
- Any places where the character sounds noticeably different? (Different session, different draft stage?)
- Any lines that feel out of register — too formal for a casual character, too casual for a formal one?

**Show vs tell in dialogue**
- Does the character's dialogue reveal their personality through what they choose to say and how?
- Or is the dialogue primarily expository — delivering information rather than characterisation?

**Authenticity**
- Does the dialogue sound like a real person talking, or does it sound written?
- Are there lines that are too smooth, too perfectly on-the-nose, too expository?
- Are there lines that feel genuinely alive and specific to this person?

---

## Step 6 — Output format

**Single character:**
```
DIALOGUE AUDIT — [Character Name]
[Count] lines across [count] chapters

ALL LINES (in story order)
Chapter-01, Scene-01: "[line]"
Chapter-01, Scene-03: "[line]"
[...]

VOICE ANALYSIS
Register:        [formal/informal/mixed — description]
Distinctiveness: [Strong/Moderate/Weak — 1-2 sentences]
Consistency:     [Consistent/Drifts — where, if drift noted]
Authenticity:    [Strong moments + any artificial-feeling lines]

STANDOUT LINES (working well)
- "[line]" (Chapter-XX) — [one sentence why]

LINES TO RECONSIDER
- "[line]" (Chapter-XX) — [one sentence why — too expository, out of register, etc.]

RECOMMENDATION
[2-3 sentences on this character's dialogue overall and what to watch going forward]
```

**Multi-character comparison:**
```
DIALOGUE COMPARISON — [Character A] vs [Character B]

[Character A] LINES
[extracted lines]

[Character B] LINES
[extracted lines]

COMPARISON
Distinctiveness:  [Are they distinguishable from each other without dialogue tags?]
Register gap:     [How different are their voices?]
Risk:             [Any lines that could be swapped between them without the reader noticing?]

RECOMMENDATION
[2-3 sentences]
```

---

## Step 7 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "dialogue" \
  --files-created "none" \
  --files-modified "none" \
  --summary "Dialogue audit for [character(s)]. [n] lines extracted across [n] chapters. [Key finding in one sentence.]" \
  --warnings "[any voice consistency issues found, or none]" \
  --vault-path "[vault_path]"
```

---

## Edge cases

| Situation | Action |
|-----------|--------|
| Character has very few lines (1-3) | Extract all, note "too few lines to assess voice pattern" |
| Author says "all" with 10+ characters | Do major characters only (protagonist + anyone with 5+ lines). Note who was skipped. |
| Character speaks in a non-English language in the text | Extract as-is, note language, do not translate |
| Internal monologue style is ambiguous | Clarify with author whether to include it, then be consistent |
| No dialogue found for a character | "No direct dialogue found for [Name] in any ingested chapter." Suggest this may be worth addressing. |
