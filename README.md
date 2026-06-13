# obsidian-writer

A Claude Code **skill** that turns Claude into your novel-writing partner and story manager inside an [Obsidian](https://obsidian.md) vault. It helps you write, organise, and audit a novel — ingesting raw drafts, tracking characters, auditing consistency, reviewing prose, and keeping a clean story bible — without ever rewriting your voice.

## What it does

You drive it with simple commands. Each one routes to a detailed instruction file:

| Command | What it does |
|---|---|
| `ingest` | Takes a raw draft, cleans it, splits scenes, creates files, logs an assessment |
| `check` | Full story audit — consistency, pacing, plot threads, scene ratings |
| `continue` | Builds a story bible + timeline and gives a "where we are" briefing |
| `resolve` | Applies a fix to flagged issues and updates affected files |
| `review` | Literary quality review — voice, prose, dialogue, originality |
| `query` | Answers a factual question about the story with exact citations |
| `stats` | Word counts, chapter lengths, pacing curve, POV distribution |
| `outline` | Generates/updates a master outline with act structure |
| `dialogue` | Extracts and audits a character's dialogue for voice consistency |
| `brainstorm` | Generates divergent story directions — options only |

## Project structure

```
obsidian-writer/
├── SKILL.md            # Main skill instructions (entry point for Claude)
├── config.md           # Your vault path, story name, author name
├── references/         # Detailed instructions for each command
├── scripts/            # Python helpers (vault setup, file creation, logging, stats)
└── templates/          # Obsidian file templates (chapters, scenes, characters, etc.)
```

When set up, your Obsidian vault is organised into `Chapters/`, `Scenes/`, `Characters/`, `Writers-Log/`, `Issues/`, and `Timeline/` folders, with an internal operations log.

## Getting started

1. Clone this repo into your Claude Code skills folder (or anywhere Claude can read it):
   ```bash
   git clone https://github.com/UpendraSurya/obsidian-writer.git
   ```
2. Open `config.md` and fill in:
   - `vault_path` — full path to your Obsidian vault folder
   - `story_name` — the name of your story project
   - `author_name` — your name (used in log entries)
3. Run first-time setup (creates the vault folder structure):
   ```bash
   python obsidian-writer/scripts/setup-vault.py \
     --vault-path "/path/to/your/vault" \
     --story-name "Your Story"
   ```
4. Start writing — just tell Claude `ingest`, `check`, `review`, etc.

## Requirements

- [Claude Code](https://claude.com/claude-code)
- Python 3
- An Obsidian vault

## Design principles

- **Never rewrites your voice** — fixes mechanics (grammar, punctuation, spelling) only.
- **Always cites specifics** — flags issues by exact chapter and scene, never vaguely.
- **Explains its reasoning** — a rating without reasoning is useless.
- **Asks when unsure** — flags ambiguity instead of guessing silently.
