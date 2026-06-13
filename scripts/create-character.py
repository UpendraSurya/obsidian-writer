#!/usr/bin/env python3
"""
create-character.py — Creates a new character profile file in the vault.
Usage: python create-character.py "Character Name"
"""

import argparse
import sys
import re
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


def sanitize_filename(name):
    # Replace spaces with hyphens, remove special chars except hyphens and alphanumerics
    name = name.strip()
    name = re.sub(r"[^\w\s-]", "", name)
    name = re.sub(r"\s+", "-", name)
    return name


def load_template(name):
    path = SKILL_DIR / "templates" / name
    if path.exists():
        return path.read_text()
    return None


def ensure_index(index_path):
    if not index_path.exists():
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(
            "# Characters\n\n"
            "This file is auto-maintained by obsidian-writer.\n\n"
            "## Character List\n\n"
        )
        print(f"  CREATE Characters/_index.md (was missing)")


def main():
    parser = argparse.ArgumentParser(description="Create a new character profile in the vault")
    parser.add_argument("name", nargs="+", help="Character name (can include spaces)")
    parser.add_argument("--vault-path", default=None, help="Override vault path from config")
    args = parser.parse_args()

    character_name = " ".join(args.name).strip()
    if not character_name:
        print("ERROR: Character name cannot be empty.")
        sys.exit(1)

    config = read_config()
    vault_path = Path(args.vault_path or config.get("vault_path", "")).expanduser().resolve()

    if not vault_path or not vault_path.exists():
        print(f"ERROR: vault_path not set or does not exist: {vault_path}")
        print("Run setup-vault.py first, or update vault_path in config.md.")
        sys.exit(1)

    characters_dir = vault_path / "Characters"
    characters_dir.mkdir(parents=True, exist_ok=True)

    filename = sanitize_filename(character_name)
    char_file = characters_dir / f"{filename}.md"
    index_file = characters_dir / "_index.md"

    if char_file.exists():
        print(f"WARNING: Character file already exists: Characters/{filename}.md")
        print("Skipping creation. Use `resolve` to update an existing character profile.")
        sys.exit(0)

    template = load_template("character-profile.md")
    if template:
        content = template.replace('name: ""', f'name: "{character_name}"')
        content = content.replace("# [Character Name]", f"# {character_name}")
    else:
        content = (
            f"---\nname: \"{character_name}\"\naliases: []\nfirst_appearance: \"\"\n"
            "status: \"active\"\nrole: \"\"\nlast_known_location: \"\"\nlast_seen_chapter: \"\"\n---\n\n"
            f"# {character_name}\n\n## Physical Description\n\n## Personality\n\n## Background\n\n"
            "## Motivations\n\n## Relationships\n\n## Character Arc Notes\n\n"
            "## Inconsistencies Flagged\n\n## Notes\n"
        )

    char_file.write_text(content)
    print(f"  CREATE Characters/{filename}.md")

    ensure_index(index_file)

    # Append to index
    with open(index_file, "a") as f:
        f.write(f"- [[Characters/{filename}]]\n")
    print(f"  UPDATE Characters/_index.md — added [[Characters/{filename}]]")

    print()
    print(f"Character created: {character_name}")
    print(f"  Profile: Characters/{filename}.md")
    print(f"  Fill in their details before running `check`.")


if __name__ == "__main__":
    main()
