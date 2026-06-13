#!/usr/bin/env python3
"""
create-chapter.py — Creates a new chapter file and scene folder in the vault.
Usage: python create-chapter.py [chapter_number]
"""

import argparse
import sys
import re
from datetime import date
from pathlib import Path


SKILL_DIR = Path(__file__).parent.parent


def read_config():
    config_path = SKILL_DIR / "config.md"
    if not config_path.exists():
        print("ERROR: config.md not found in skill directory.")
        sys.exit(1)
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


def format_chapter_name(template, n):
    # Support {n:02}, {n:03}, {n} etc
    try:
        return template.format(n=n)
    except (KeyError, ValueError):
        return f"Chapter-{n:02}"


def load_template(name):
    path = SKILL_DIR / "templates" / name
    if path.exists():
        return path.read_text()
    return None


def main():
    parser = argparse.ArgumentParser(description="Create a new chapter file in the vault")
    parser.add_argument("chapter_number", type=int, help="Chapter number (positive integer)")
    parser.add_argument("--vault-path", default=None, help="Override vault path from config")
    args = parser.parse_args()

    if args.chapter_number < 1:
        print("ERROR: Chapter number must be a positive integer.")
        sys.exit(1)

    chapter_num = args.chapter_number
    config = read_config()
    vault_path = Path(args.vault_path or config.get("vault_path", "")).expanduser().resolve()
    naming = config.get("chapter_naming", "Chapter-{n:02}")

    if not vault_path or not vault_path.exists():
        print(f"ERROR: vault_path not set or does not exist: {vault_path}")
        print("Run setup-vault.py first, or update vault_path in config.md.")
        sys.exit(1)

    chapter_name = format_chapter_name(naming, chapter_num)
    chapter_file = vault_path / "Chapters" / f"{chapter_name}.md"
    scenes_folder = vault_path / "Scenes" / chapter_name

    # Check if chapter already exists
    if chapter_file.exists():
        print(f"WARNING: Chapter file already exists: {chapter_file}")
        print("Skipping chapter file creation. Delete or rename it if you want to start fresh.")
        skip_chapter = True
    else:
        skip_chapter = False

    template = load_template("chapter.md")
    if template:
        content = template.replace('chapter_number: ""', f'chapter_number: "{chapter_num}"')
        content = content.replace('date_ingested: ""', f'date_ingested: "{date.today()}"')
        content = content.replace("# Chapter [Number]", f"# {chapter_name}")
    else:
        content = f"---\nchapter_number: \"{chapter_num}\"\ntitle: \"\"\ndate_ingested: \"{date.today()}\"\nword_count: \"\"\nstatus: \"draft\"\nscenes: []\n---\n\n# {chapter_name}\n"

    if not skip_chapter:
        chapter_file.parent.mkdir(parents=True, exist_ok=True)
        chapter_file.write_text(content)
        print(f"  CREATE Chapters/{chapter_name}.md")

    if scenes_folder.exists():
        print(f"  SKIP   Scenes/{chapter_name}/ — already exists")
    else:
        scenes_folder.mkdir(parents=True, exist_ok=True)
        print(f"  CREATE Scenes/{chapter_name}/")

    print()
    print(f"Chapter {chapter_num} ready: {chapter_name}")
    if not skip_chapter:
        print(f"  File:   Chapters/{chapter_name}.md")
    print(f"  Scenes: Scenes/{chapter_name}/")


if __name__ == "__main__":
    main()
