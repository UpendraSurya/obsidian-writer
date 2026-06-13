# obsidian-writer — Configuration

Edit this file to configure your writing workspace.
All fields are required unless marked optional.

---

```yaml
vault_path: "/Users/upendrasuryajonnalagadda/book1"  # Absolute path to your Obsidian vault folder
                                  # Example: /Users/yourname/Documents/MyNovel
                                  # Must exist on disk before running setup

story_name: "My Story"            # Name of your current project
                                  # Used in log headers and story bible

author_name: ""                   # Your name — used in log entries
                                  # Example: Jane Smith

chapter_naming: "Chapter-{n:02}" # Naming format for chapter files
                                  # {n:02} = Chapter-01, Chapter-02 etc
                                  # Change to "Chapter-{n:03}" for 3-digit padding

rating_style: "numeric"           # How chapters are rated in the writers log
                                  # numeric      = score out of 10 (e.g. 7/10)
                                  # descriptive  = Good / Needs Work / Poor

log_level: "detailed"             # How much detail goes in the ops log
                                  # minimal  = actions only (files created/modified)
                                  # detailed = full summaries, warnings, notes
```

---

## Quick start

1. Fill in `vault_path` with the full path to your Obsidian vault
2. Set `story_name` to your project name
3. Set `author_name` to your name
4. Tell Claude: `ingest` with your first chapter pasted in, or `continue` to pick up where you left off

If this is your first time, Claude will run the vault setup automatically when you give your first command.
