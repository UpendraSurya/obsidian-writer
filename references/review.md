# review — Reference Instructions

Full instructions for the `review` command. Read this completely before acting.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Handle early-draft situations

Scan `[vault_path]/Chapters/` and count chapter files.

If only 1 or 2 chapters exist:
> "You have [count] chapter(s). With this little material, some patterns — especially voice consistency and long-arc pacing — are difficult to assess accurately. I'll review what exists, but treat these findings as early signals rather than definitive judgements."

Proceed with the review regardless. Just note this caveat in the report header.

---

## Step 3 — Load all chapters

Read all chapter files in `[vault_path]/Chapters/` in chapter order.
Read all scene files in `[vault_path]/Scenes/` for cross-referencing.
Read all character profiles in `[vault_path]/Characters/` — especially dialogue and speech pattern notes.

---

## Step 4 — Voice consistency analysis

Read the full manuscript looking for shifts in narrative voice.

Assess:
- Is the narrative register (formal/informal, detached/intimate, dry/lyrical) consistent throughout?
- Does the author's characteristic phrasing appear consistently, or does it drift?
- Are there sections that feel written by a different person? (Different chapter? Different session?)
- Does the POV voice match the character whose perspective it is, consistently?

Flag:
- Specific chapters or scenes where voice shifts noticeably
- Possible causes (different writing session, different draft stage, genre confusion)
- Whether the shift is likely intentional (deliberate contrast) or accidental

Do not describe the author's voice to them as if it's a flaw. Voice is theirs. Only flag where it becomes inconsistent with itself.

---

## Step 5 — Prose quality analysis

Assess sentence-level writing across four sub-dimensions:

**Sentence variety:**
- Is there a mix of short and long sentences?
- Are there passages where every sentence follows the same rhythm? (Often: [subject] [verb] [object]. Repeated. Gets monotonous.) Flag these.
- Are there passages where the sentence variation is effective and creates rhythm? Note these as strengths.

**Rhythm:**
- Read passages aloud mentally. Does the prose flow, or does it stumble?
- Flag awkward constructions, sentences that don't land cleanly, or transitions that feel abrupt.

**Word choice quality:**
- Are the words doing precise work, or are there vague filler words (very, really, somewhat, a bit, kind of)?
- Are there clichés? List specific ones if found — do not generalise.
- Are there moments where word choice is strikingly good? Note these specifically.

**Overwriting / underwriting:**
- Are there passages with excessive adverbs or adjectives that weaken rather than strengthen?
- Are there passages that are stripped too bare — important moments that needed more?

---

## Step 6 — Dialogue authenticity analysis

For each named character who has significant dialogue:

- Does their vocabulary, sentence length, and speech patterns feel consistent with their character?
- Do all characters sound distinct from each other? Or do they all sound like the same person?
- Is there a character who speaks in a noticeably less distinct voice than others?
- Does dialogue feel like real speech, or does it feel written (too smooth, too on-the-nose, too expository)?

Flag:
- Characters who sound identical to each other (cite chapter and scene)
- Dialogue passages that feel artificially expository ("As you know, Bob..." style)
- Dialogue that breaks character (a formal character suddenly speaking casually without reason)
- Dialogue moments that work exceptionally well (specificity of voice)

---

## Step 7 — Show vs tell analysis

Identify the balance between showing and telling across the manuscript.

**Telling** (not inherently bad — efficient for transitions):
- "He was angry."
- "Three years passed."
- "She was the kind of woman who..."

**Showing** (more immersive, more space-consuming):
- Action, reaction, physical detail, dialogue

Flag:
- Emotional moments that are told rather than shown — where the emotion would land harder if dramatised
- Backstory dumps that interrupt narrative momentum
- Passages where telling is appropriate and well-used (note as a strength — not all telling is weak)

Note the overall ratio: heavy on telling, balanced, or heavy on showing. Is it appropriate for the genre and pacing?

---

## Step 8 — Originality assessment

This is qualitative analysis, not legal analysis.

Assess:
- Does the story feel like it has a distinct angle or perspective?
- Are there character types, plot structures, or settings that closely resemble well-known works?
- Are there passages, scenes, or plot beats that feel derivative — not just influenced by, but structurally identical to, a known work?

**Benchmark comparison:**
Compare structural and stylistic patterns against general literary standards for the apparent genre. Be specific:
- Do not say "this reads like [Author]" without explaining what specifically resembles it
- If a resemblance exists, name: what the resemblance is, how close it is, whether it crosses from reference/influence into imitation

**Imitation risk flag:**
If any passage, character type, or plot structure is close enough to a known work to be a concern:
> "Imitation risk: [Scene/character/plot beat] in Chapter-[X] closely resembles [specific work] in that [specific description of similarity]. This may be worth reconsidering or differentiating."

Be specific and factual. Do not accuse — flag and explain.

---

## Step 9 — Genre benchmark comparison

Note the apparent genre (infer from content if not stated).

Compare the manuscript against general craft standards for that genre:
- Are genre conventions being met where they should be, subverted intentionally, or accidentally missed?
- Is the pacing appropriate for the genre?
- Are reader expectations being set up and paid off in ways the genre requires?

If the author's genre is unconventional, hybrid, or experimental:
> "This appears to be [genre/hybrid]. I'm adjusting benchmarks to reflect this — not applying [standard genre] norms where they don't apply."

---

## Step 10 — Author request: compare against specific novel

If the author asks: "compare this against [specific novel]" — do so.

Note clearly:
> "This is a qualitative craft comparison, not a legal or intellectual property analysis. It assesses technique and structure, not ownership."

Be specific about what you are comparing: structure, pacing, prose style, character type — not just "similar feel".

---

## Step 11 — Save the literary quality report

Save to `[vault_path]/Writers-Log/review-[YYYY-MM-DD].md`

Structure:
```markdown
---
date: [today]
chapters_reviewed: [count]
command: review
---

# Literary Review — [Story Name] — [Date]

> Early draft note: [if applicable]

## Voice Consistency
[Findings]

## Prose Quality
[Findings — sentence variety, rhythm, word choice, over/under writing]

## Dialogue Authenticity
[Findings per character]

## Show vs Tell
[Overall ratio assessment + specific flags]

## Originality
[Assessment + any imitation risk flags]

## Genre Benchmark
[How manuscript measures against genre standards]

## Strengths
[Specific moments that work well — always include this section]

## Priority Areas for Revision
[Top 3-5 specific, actionable items ranked by impact]
```

---

## Step 12 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "review" \
  --files-created "Writers-Log/review-[date].md" \
  --files-modified "none" \
  --summary "Literary review complete. [X] chapters analysed. [X] voice consistency flags. [X] imitation risk flags. Report saved." \
  --warnings "[any imitation risk flags, or none]"
```

---

## Step 13 — Summary output to author

```
LITERARY REVIEW COMPLETE — [Story Name]

Chapters reviewed: [count]

Key findings:
  Voice consistency:    [one-sentence summary]
  Prose quality:        [one-sentence summary]
  Dialogue:             [one-sentence summary]
  Show vs tell:         [one-sentence summary]
  Originality:          [one-sentence summary]

Strengths: [2-3 specific notes]

Priority revision areas:
  1. [Most impactful item]
  2. [Second item]
  3. [Third item]

Full report: Writers-Log/review-[date].md
```

---

## Edge case reference

| Situation | Action |
|-----------|--------|
| 1-2 chapters only | Note patterns are early signals, review what exists |
| Author asks comparison to specific novel | Do so with explicit qualitative-not-legal caveat |
| Unconventional genre | Adjust benchmarks, do not impose standard genre norms |
| Imitation risk found | Flag specifically with evidence — do not vague-gesture at it |
| Voice is genuinely strong throughout | Say so clearly — this is data too, not just a consolation |
