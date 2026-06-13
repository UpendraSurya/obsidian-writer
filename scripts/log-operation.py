#!/usr/bin/env python3
"""
log-operation.py — Prepends an operation entry to the vault's ops-log.md.
Usage: python log-operation.py --command ingest --files-created "file1, file2" \
         --files-modified "none" --summary "..." --warnings "none"
"""

import argparse
import re
import sys
from datetime import datetime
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


def load_template():
    path = SKILL_DIR / "templates" / "ops-log-template.md"
    if path.exists():
        return path.read_text()
    return "---\nstory_name: \"\"\ncreated: \"\"\ntotal_operations: 0\n---\n\n# Operations Log\n\nEntries are in reverse chronological order — newest first.\n\n---\n"


def parse_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}, text
    fm_text = match.group(1)
    body = text[match.end():]
    fm = {}
    for line in fm_text.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip().strip('"')
    return fm, body


def rebuild_frontmatter(fm):
    lines = ["---"]
    for k, v in fm.items():
        if k == "total_operations":
            lines.append(f"{k}: {v}")
        else:
            lines.append(f'{k}: "{v}"')
    lines.append("---")
    return "\n".join(lines) + "\n"


def ensure_ops_log(ops_log_path, story_name):
    if ops_log_path.exists():
        return
    ops_log_path.parent.mkdir(parents=True, exist_ok=True)
    template = load_template()
    from datetime import date
    content = template.replace('story_name: ""', f'story_name: "{story_name}"')
    content = content.replace('created: ""', f'created: "{date.today()}"')
    ops_log_path.write_text(content)
    print(f"  CREATE .obsidian-writer/ops-log.md (was missing)")


def main():
    parser = argparse.ArgumentParser(description="Log an operation to the vault ops log")
    parser.add_argument("--command", required=True, help="Command that ran (e.g. ingest, check)")
    parser.add_argument("--files-created", default="none", help="Comma-separated list of files created")
    parser.add_argument("--files-modified", default="none", help="Comma-separated list of files modified")
    parser.add_argument("--summary", required=True, help="1-2 sentence summary of what happened")
    parser.add_argument("--warnings", default="none", help="Warnings raised, or 'none'")
    parser.add_argument("--vault-path", default=None, help="Override vault path from config")
    args = parser.parse_args()

    config = read_config()
    vault_path = Path(args.vault_path or config.get("vault_path", "")).expanduser().resolve()
    story_name = config.get("story_name", "My Story")
    log_level = config.get("log_level", "detailed")

    if not vault_path or not vault_path.exists():
        print(f"ERROR: vault_path not set or does not exist: {vault_path}")
        sys.exit(1)

    ops_log_path = vault_path / ".obsidian-writer" / "ops-log.md"
    ensure_ops_log(ops_log_path, story_name)

    text = ops_log_path.read_text()
    fm, body = parse_frontmatter(text)

    # Increment operation counter
    try:
        total = int(fm.get("total_operations", "0")) + 1
    except ValueError:
        total = 1
    fm["total_operations"] = str(total)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    if log_level == "minimal":
        entry = (
            f"## [{timestamp}] — {args.command.upper()}\n"
            f"**Files Created:** {args.files_created}\n"
            f"**Files Modified:** {args.files_modified}\n"
            f"---\n"
        )
    else:
        entry = (
            f"## [{timestamp}] — {args.command.upper()}\n"
            f"**Files Created:** {args.files_created}\n"
            f"**Files Modified:** {args.files_modified}\n"
            f"**Summary:** {args.summary}\n"
            f"**Warnings:** {args.warnings}\n"
            f"---\n"
        )

    # Find the insertion point — after the separator comment line or header
    insert_marker = "<!-- New entries are prepended here by log-operation.py -->"
    fallback_marker = "---\n"

    if insert_marker in body:
        body = body.replace(insert_marker, insert_marker + "\n\n" + entry, 1)
    else:
        # Prepend after the last --- header separator in body
        idx = body.find("---\n")
        if idx != -1:
            body = body[:idx + 4] + "\n" + entry + body[idx + 4:]
        else:
            body = body + "\n" + entry

    new_text = rebuild_frontmatter(fm) + body
    ops_log_path.write_text(new_text)

    print(f"  LOG    Operation #{total} logged to .obsidian-writer/ops-log.md")
    print(f"         Command: {args.command} | {timestamp}")


if __name__ == "__main__":
    main()
