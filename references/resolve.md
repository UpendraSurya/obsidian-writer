# resolve — Reference Instructions

Full instructions for the `resolve` command. Read this completely before acting.

---

## Step 1 — Read config and confirm vault

1. Read `obsidian-writer/config.md`
2. Confirm `vault_path` is set and exists
3. If not configured — stop and run First-Time Setup from SKILL.md

---

## Step 2 — Load and present open issues

Read all files in `[vault_path]/Issues/`:
- `consistency-issues.md`
- `scene-issues.md`
- Any other issue files present

Filter for issues where `resolved: false`.

Present a numbered list to the author:

```
OPEN ISSUES ([count] total)

[CI-001] [HIGH] Chapter-02, Scene-01 — Character consistency
Marcus described as having blue eyes in Chapter-01, brown eyes here.

[CI-002] [MEDIUM] Chapter-03, Scene-02 — Timeline
Sara arrives in Paris "two days after leaving London" but Chapter-02 placed her departure as Thursday and arrival as Friday.

[SI-001] [LOW] Chapter-04, Scene-03 — Pacing
Scene runs 1,200 words of uninterrupted interior monologue with no external event to anchor it.

Enter the number of the issue you want to resolve, or "all" to tackle them in order.
```

If no open issues exist:
> "No open issues found in Issues/. Your story is clean — or you haven't run `check` yet. Try `check` to run a full audit."

---

## Step 3 — Author selects issue and provides fix

Wait for the author to:
1. Select an issue number (or "all")
2. Provide their fix — this can be:
   - New or replacement scene text
   - A correction or instruction ("Change Marcus's eye colour to brown throughout")
   - A decision ("The Thursday departure is wrong — change it to Tuesday")

If the author provides replacement text, it becomes the canonical version of that scene.
If the author provides an instruction, apply it — do not invent the text yourself unless asked.

---

## Step 4 — Identify all affected files

Before making any changes, map out everything that needs updating:

- Which scene files reference this issue?
- Which chapter files contain those scenes?
- Does the fix affect a character's profile? (Change to appearance, personality, backstory, relationship)
- Does the fix affect the timeline? (Change to dates, sequence, duration)
- Does the fix affect the story bible? (Change to a major plot point, character status, location)

List this mapping explicitly before making changes:
> "This fix will affect: Scenes/Chapter-02/Scene-01.md, Chapters/Chapter-02.md, Characters/Marcus.md"

---

## Step 5 — Apply the fix

Apply changes in this order:

**Scene files first:**
- Read the original scene file
- Apply the fix — change only what the issue requires
- Preserve the author's voice and style throughout
- Update `Continuity Flags` section to note: "Resolved [issue-id] — [date]"

**Chapter file:**
- If the fix changes scene content, ensure the chapter file reflects it (if chapter contains embedded scene text)
- Update `status` field only if the author directs it

**Character profile (if affected):**
- Read the character's profile
- Update only the field that the fix changes (e.g. physical description)
- Add a note in `Inconsistencies Flagged` section: "Resolved [issue-id]: [what changed] — [date]"

**Timeline (if affected):**
- Read the relevant timeline entry files
- Update event descriptions or dates as needed
- If sequence changes, update `story_date` fields and re-order accordingly

**Story bible (if affected):**
- Update the relevant section (Active Characters, Unresolved Plot Threads etc)
- Preserve author-written sections

---

## Step 6 — Check for secondary issues

After applying the fix, read any scenes that reference the changed content and check:
- Does this fix create a new inconsistency elsewhere?
- Does it contradict an existing character profile in a way that wasn't already flagged?
- Does it affect timeline entries that weren't in your original affected-files list?

If a new inconsistency is created:
> "Warning: This fix creates a new issue. [Describe it.] Adding to Issues/consistency-issues.md as [CI-XXX]."

Add it to the issues file immediately.

---

## Step 7 — Contradiction with existing character profile

If the author's fix contradicts an established character profile:
> "Heads up: [Character Name]'s profile states [X], but this fix would set it to [Y]. These contradict. Do you want to: (1) update the profile to match the fix, or (2) adjust the fix to match the profile?"

Wait for the author's decision before proceeding.

---

## Step 8 — Mark issue as resolved

In the issue file, update the issue's frontmatter:
```yaml
resolved: true
resolution_date: [today's date]
```

Add a note in the `Resolution Notes` section explaining what was changed and where.

If the author asks to re-open an issue already marked `resolved: true`:
> "This issue was marked resolved on [date]. Do you want to re-open it?"

Update `resolved: false` and clear `resolution_date` if they confirm.

---

## Step 9 — Log the operation

```bash
python obsidian-writer/scripts/log-operation.py \
  --command "resolve" \
  --files-created "[any new files created, or none]" \
  --files-modified "[list all files modified]" \
  --summary "Resolved issue [ID]: [one-sentence description of fix applied]. [Any secondary issues created or none.]" \
  --warnings "[any secondary issues flagged, or none]"
```

---

## Step 10 — Summary output to author

```
ISSUE RESOLVED — [Issue ID]

Fix applied to:
  [file 1]
  [file 2]
  ...

Secondary issues found: [count or none]
  [ID] if any — use `resolve` again to address

Issue marked resolved in: Issues/[file]
```

---

## Edge case reference

| Situation | Action |
|-----------|--------|
| Fix creates new inconsistency | Flag immediately, add to Issues — do not silently ignore |
| Fix contradicts character profile | Alert author, present both options, wait for decision |
| Issue already marked resolved | Alert author, ask if they want to re-open it |
| Author says "fix all issues" | Work through them sequentially, checking after each for secondary issues |
| Fix involves deleting a scene | Confirm with author before deleting — suggest archiving instead |
| Author's fix is ambiguous | Ask one clarifying question before making changes |
