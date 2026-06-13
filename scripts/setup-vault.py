#!/usr/bin/env python3
"""
setup-vault.py — Creates the full obsidian-writer vault folder structure.
Usage: python setup-vault.py --vault-path /path/to/vault --story-name "My Story"
"""

import argparse
import os
import sys
from datetime import date
from pathlib import Path


SKILL_DIR = Path(__file__).parent.parent


def read_config():
    config_path = SKILL_DIR / "config.md"
    if not config_path.exists():
        return {}
    config = {}
    in_code_block = False
    with open(config_path) as f:
        for line in f:
            line = line.rstrip()
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block and ":" in line:
                key, _, value = line.partition(":")
                key = key.strip()
                value = value.split("#")[0].strip().strip('"')
                if key and value:
                    config[key] = value
    return config


def load_template(template_name):
    template_path = SKILL_DIR / "templates" / template_name
    if template_path.exists():
        return template_path.read_text()
    return None


def create_dir(path, label):
    if path.exists():
        print(f"  SKIP  {label} — already exists")
        return False
    path.mkdir(parents=True, exist_ok=True)
    print(f"  CREATE {label}")
    return True


def create_file(path, content, label):
    if path.exists():
        print(f"  SKIP  {label} — already exists")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"  CREATE {label}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Set up obsidian-writer vault structure")
    parser.add_argument("--vault-path", required=True, help="Absolute path to Obsidian vault folder")
    parser.add_argument("--story-name", default=None, help="Name of the story project")
    args = parser.parse_args()

    vault_path = Path(args.vault_path).expanduser().resolve()
    config = read_config()
    story_name = args.story_name or config.get("story_name", "My Story")

    print(f"\nobsidian-writer vault setup")
    print(f"Vault path:  {vault_path}")
    print(f"Story name:  {story_name}")
    print()

    # Validate vault path
    if not vault_path.exists():
        print(f"ERROR: vault_path does not exist: {vault_path}")
        print("Please create the folder first or provide a valid path.")
        sys.exit(1)

    if not vault_path.is_dir():
        print(f"ERROR: vault_path is not a directory: {vault_path}")
        sys.exit(1)

    # Check if vault already has content
    existing = list(vault_path.iterdir())
    if existing:
        obsidian_writer_exists = (vault_path / ".obsidian-writer").exists()
        if not obsidian_writer_exists:
            print(f"WARNING: vault_path already contains {len(existing)} item(s).")
            print("Will create missing folders/files only — no existing content will be overwritten.")
            print()

    print("Creating folder structure...")
    folders = [
        (vault_path / "Chapters",              "Chapters/"),
        (vault_path / "Scenes",                "Scenes/"),
        (vault_path / "Characters",            "Characters/"),
        (vault_path / "Writers-Log",           "Writers-Log/"),
        (vault_path / "Issues",                "Issues/"),
        (vault_path / "Timeline",              "Timeline/"),
        (vault_path / ".obsidian-writer",      ".obsidian-writer/"),
    ]

    folders_created = 0
    for folder_path, label in folders:
        if create_dir(folder_path, label):
            folders_created += 1

    print()
    print("Creating initial files...")
    files_created = 0

    # Characters/_index.md
    index_content = f"# Characters — {story_name}\n\n" \
                    "This file is auto-maintained by obsidian-writer.\n" \
                    "Each character has their own profile file linked below.\n\n" \
                    "## Character List\n\n" \
                    "<!-- Characters are added here automatically during ingest -->\n"
    if create_file(vault_path / "Characters" / "_index.md", index_content, "Characters/_index.md"):
        files_created += 1

    # _story-bible.md
    bible_template = load_template("story-bible.md")
    if bible_template:
        bible_content = bible_template.replace('story_name: ""', f'story_name: "{story_name}"')
        bible_content = bible_content.replace('last_updated: ""', f'last_updated: "{date.today()}"')
        bible_content = bible_content.replace('total_chapters: ""', 'total_chapters: "0"')
        bible_content = bible_content.replace('total_words: ""', 'total_words: "0"')
        bible_content = bible_content.replace("# Story Bible — [Story Name]", f"# Story Bible — {story_name}")
    else:
        bible_content = f"---\nstory_name: \"{story_name}\"\nlast_updated: \"{date.today()}\"\ntotal_chapters: \"0\"\ntotal_words: \"0\"\n---\n\n# Story Bible — {story_name}\n"

    if create_file(vault_path / "_story-bible.md", bible_content, "_story-bible.md"):
        files_created += 1

    # .obsidian-writer/ops-log.md
    ops_template = load_template("ops-log-template.md")
    if ops_template:
        ops_content = ops_template.replace('story_name: ""', f'story_name: "{story_name}"')
        ops_content = ops_content.replace('created: ""', f'created: "{date.today()}"')
    else:
        ops_content = f"---\nstory_name: \"{story_name}\"\ncreated: \"{date.today()}\"\ntotal_operations: 0\n---\n\n# Operations Log\n\nEntries are in reverse chronological order — newest first.\n\n---\n"

    if create_file(vault_path / ".obsidian-writer" / "ops-log.md", ops_content, ".obsidian-writer/ops-log.md"):
        files_created += 1

    # Issues stubs
    for issues_file, issue_label in [
        ("consistency-issues.md", "Issues/consistency-issues.md"),
        ("scene-issues.md", "Issues/scene-issues.md"),
    ]:
        stub = f"# {issues_file.replace('-', ' ').replace('.md', '').title()} — {story_name}\n\n" \
               "Issues are added here during `check` and `ingest` commands.\n\n" \
               "<!-- Issues go below this line -->\n"
        if create_file(vault_path / "Issues" / issues_file, stub, issue_label):
            files_created += 1

    print()
    print("=" * 50)
    print(f"VAULT SETUP COMPLETE")
    print(f"  Folders created: {folders_created}")
    print(f"  Files created:   {files_created}")
    print(f"  Vault location:  {vault_path}")
    print()
    print("Next step: run `ingest` with your first chapter, or `continue` to pick up where you left off.")


if __name__ == "__main__":
    main()
