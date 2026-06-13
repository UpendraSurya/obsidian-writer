# brainstorm — Reference Instructions

Full instructions for the `brainstorm` command. Read this completely before acting.

---

## Purpose

The brainstorm command generates divergent story directions for the author to consider. It is not a writing command — it produces options, not prose. The author decides what to use, ignore, or combine. Nothing is committed to any file unless the author says so.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Load story context

Read:
1. `[vault_path]/_story-bible.md` — full context, current tone, last beat, next logical beat
2. All character profiles in `[vault_path]/Characters/`
3. `[vault_path]/Issues/` — any unresolved issues (fixes may become story directions)
4. The most recent chapter file (last ingested) — for exact current story position

---

## Step 3 — Identify the brainstorm target

The author will either:
- Ask for general next directions: "brainstorm" (with no argument)
- Ask about a specific problem: "brainstorm how to resolve the shopkeeper thread"
- Ask about a character: "brainstorm where to take Carme next"
- Ask about a plot structure problem: "brainstorm how to get to the climax from here"

If no specific target, default to: "what could happen in the next chapter?"

---

## Step 4 — Diverge before converging

Generate **at least 4 distinct directions**. Make them genuinely different from each other — not variations on the same idea.

Apply these pressure tests to each direction before including it:
- Does it follow from what has been established? (It must be earned by the story so far)
- Is it surprising but not arbitrary? (It should feel inevitable in retrospect)
- Does it create new problems for the protagonist? (Stories need pressure)
- Does it honour the current tone? (Or if it shifts tone, is that intentional and noted?)

Include at least one direction that:
- Is conservative (natural next step, low risk)
- Is bold (significant escalation or reversal)
- Resolves an existing thread
- Opens a new thread the author may not have considered

---

## Step 5 — Format the directions

```
BRAINSTORM — [Target: next chapter / character / specific problem]
Based on: [story name] through Chapter-XX

DIRECTION 1 — [Short name]
[2-4 sentences describing what could happen, what it would mean for characters, what it would open or close]
Risk level: Low / Medium / High
Best if: [one sentence on what this direction serves — pacing, character, plot, theme]

DIRECTION 2 — [Short name]
[...]

DIRECTION 3 — [Short name]
[...]

DIRECTION 4 — [Short name]
[...]

COMBINATIONS
[1-2 sentences on whether any directions could be merged or sequenced — optional, only if genuinely useful]

NOTES
- These are options, not recommendations. All of them are consistent with the story so far.
- To develop any direction: say "expand direction [N]" or "ingest" with your draft when you've written it.
```

---

## Step 6 — "Expand direction N" handling

If the author says "expand direction 2" or similar:

- Take that direction and develop it further: scene-level beats (not prose), what would happen in each beat, what it would require from characters, what it would set up
- Still no prose — just beats and implications
- End with: "Ready to write this? Say `ingest` when your draft is done."

---

## Step 7 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "brainstorm" \
  --files-created "none" \
  --files-modified "none" \
  --summary "Brainstorm generated for [target]. [n] directions produced. No files modified." \
  --warnings "none" \
  --vault-path "[vault_path]"
```

---

## Rules for brainstorming

- **Never write prose.** Directions are described, not written.
- **Never recommend.** Present options neutrally. The author decides.
- **Never contradict established story facts.** All directions must be consistent with what exists.
- **Never force genre conventions.** If the story is quiet and literary, don't suddenly suggest a car chase.
- **Stay in the story's register.** Match the tone of the existing material.

---

## Edge cases

| Situation | Action |
|-----------|--------|
| No chapters yet | Brainstorm opening chapter options instead. Ask for genre/tone preference first. |
| Author rejects all directions | Ask what's wrong with each, then generate 4 more in a different direction |
| Author says "I don't know what to do" (general stuck) | Read the unresolved plot threads and generate one direction per thread |
| Author asks for "something unexpected" | Generate all 4 directions as bold/surprising options, note that they're all higher-risk |
| Story has open issues | Include one direction that directly addresses the highest-priority unresolved issue |
