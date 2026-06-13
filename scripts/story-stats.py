#!/usr/bin/env python3
"""
story-stats.py — Collects word count and structural stats from a vault.
Usage: python story-stats.py --vault-path /path/to/vault
"""

import argparse
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path


SKILL_DIR = Path(__file__).parent.parent
WORDS_PER_MINUTE = 250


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


def strip_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---\n", 3)
        if end != -1:
            return text[end + 5:]
    return text


def parse_frontmatter(text):
    fm = {}
    if not text.startswith("---"):
        return fm
    end = text.find("\n---\n", 3)
    if end == -1:
        return fm
    fm_text = text[4:end]
    for line in fm_text.splitlines():
        if ":" in line:
            k, _, v = line.partition(":")
            raw = v.strip().strip('"')
            # parse lists like ["a", "b"]
            if raw.startswith("[") and raw.endswith("]"):
                items = re.findall(r'"([^"]*)"', raw)
                if not items:
                    items = [x.strip() for x in raw[1:-1].split(",") if x.strip()]
                fm[k.strip()] = items
            else:
                fm[k.strip()] = raw
    return fm


def count_words(text):
    body = strip_frontmatter(text)
    # Remove markdown headers, links, etc.
    body = re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL)
    body = re.sub(r"\[.*?\]\(.*?\)", "", body)
    words = re.findall(r"\b\w+\b", body)
    return len(words)


def reading_time(words):
    minutes = words / WORDS_PER_MINUTE
    if minutes < 60:
        return f"{round(minutes)}m"
    hours = int(minutes // 60)
    mins = round(minutes % 60)
    return f"{hours}h {mins}m"


def parse_date(date_str):
    if not date_str:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
        try:
            return datetime.strptime(date_str.strip(), fmt).date()
        except ValueError:
            continue
    return None


def chapter_sort_key(path):
    m = re.search(r"(\d+)", path.stem)
    return int(m.group(1)) if m else 999


def main():
    parser = argparse.ArgumentParser(description="Generate story statistics from vault")
    parser.add_argument("--vault-path", default=None, help="Override vault path from config")
    args = parser.parse_args()

    config = read_config()
    vault_path = Path(args.vault_path or config.get("vault_path", "")).expanduser().resolve()
    story_name = config.get("story_name", "My Story")

    if not vault_path or not vault_path.exists():
        print(f"ERROR: vault_path not set or does not exist: {vault_path}")
        sys.exit(1)

    chapters_dir = vault_path / "Chapters"
    scenes_dir = vault_path / "Scenes"

    if not chapters_dir.exists():
        print("ERROR: No Chapters/ folder found. Run setup-vault first.")
        sys.exit(1)

    chapter_files = sorted(chapters_dir.glob("*.md"), key=chapter_sort_key)
    if not chapter_files:
        print("No chapters found in Chapters/.")
        sys.exit(0)

    # --- Collect chapter data ---
    chapters = []
    all_dates = []
    status_counts = Counter()
    all_pov = Counter()
    all_characters = Counter()
    character_pairs = Counter()

    for cf in chapter_files:
        text = cf.read_text()
        fm = parse_frontmatter(text)
        wc_str = fm.get("word_count", "")
        try:
            wc = int(wc_str) if wc_str else count_words(text)
        except ValueError:
            wc = count_words(text)

        ch_num = fm.get("chapter_number", "?")
        title = fm.get("title", "")
        status = fm.get("status", "draft")
        date_str = fm.get("date_ingested", "")
        dt = parse_date(date_str)
        if dt:
            all_dates.append(dt)

        status_counts[status] += 1

        # Count scenes for this chapter
        scene_folder = scenes_dir / cf.stem
        scene_files = sorted(scene_folder.glob("*.md"), key=chapter_sort_key) if scene_folder.exists() else []
        scene_count = len(scene_files)

        scene_wcs = []
        for sf in scene_files:
            stxt = sf.read_text()
            sfm = parse_frontmatter(stxt)
            swc = count_words(stxt)
            scene_wcs.append(swc)

            pov = sfm.get("pov_character", "unspecified")
            if pov:
                all_pov[pov] += 1

            chars = sfm.get("characters_present", [])
            if isinstance(chars, list):
                for c in chars:
                    if c:
                        all_characters[c] += 1
                # pairs
                chars_clean = [c for c in chars if c]
                for i in range(len(chars_clean)):
                    for j in range(i + 1, len(chars_clean)):
                        pair = tuple(sorted([chars_clean[i], chars_clean[j]]))
                        character_pairs[pair] += 1

        chapters.append({
            "num": ch_num,
            "title": title,
            "status": status,
            "words": wc,
            "scenes": scene_count,
            "date": dt,
            "stem": cf.stem,
        })

    # --- Totals ---
    total_words = sum(c["words"] for c in chapters)
    total_scenes = sum(c["scenes"] for c in chapters)
    n_chapters = len(chapters)
    avg_chapter = total_words // n_chapters if n_chapters else 0
    avg_scene = total_words // total_scenes if total_scenes else 0
    longest = max(chapters, key=lambda c: c["words"])
    shortest = min(chapters, key=lambda c: c["words"])

    # --- Pacing flags ---
    heavy = [c for c in chapters if c["words"] > avg_chapter * 1.5]
    light = [c for c in chapters if c["words"] < avg_chapter * 0.5 and c["words"] > 0]

    # --- Velocity ---
    velocity_note = ""
    days_to_80k = ""
    if len(all_dates) >= 2:
        first_date = min(all_dates)
        last_date = max(all_dates)
        days = (last_date - first_date).days or 1
        wpd = total_words // days
        velocity_note = f"  Days writing:         {days}\n  Words/day:            {wpd}"
        if wpd > 0:
            days_remaining = (80000 - total_words) // wpd
            days_to_80k = f"\n  Est. days to 80k:     {max(0, days_remaining)}"
    else:
        velocity_note = "  Velocity:             Insufficient date range (all chapters same date)"

    # --- Projection ---
    projection = ""
    if n_chapters >= 3 and avg_chapter > 0:
        p25 = avg_chapter * 25
        p30 = avg_chapter * 30
        projection = (
            f"\nPROJECTION\n"
            f"  Current avg:          {avg_chapter} words/chapter\n"
            f"  At 25 chapters:       ~{p25:,} words ({reading_time(p25)} reading)\n"
            f"  At 30 chapters:       ~{p30:,} words ({reading_time(p30)} reading)"
        )

    # --- Output ---
    print(f"\nSTORY STATS — {story_name}")
    print(f"Generated: {date.today()}")
    print("=" * 40)

    print(f"\nMANUSCRIPT")
    print(f"  Total words:          {total_words:,}")
    print(f"  Total chapters:       {n_chapters}")
    print(f"  Total scenes:         {total_scenes}")
    print(f"  Reading time:         {reading_time(total_words)}")
    status_str = " | ".join(f"{v} {k}" for k, v in sorted(status_counts.items()))
    print(f"  Status:               {status_str}")

    print(f"\nCHAPTER BREAKDOWN")
    print(f"  {'Chapter':<12} {'Words':>6}  {'Scenes':>6}  Status")
    print(f"  {'-'*12} {'-'*6}  {'-'*6}  {'-'*8}")
    for c in chapters:
        title_part = f" — {c['title']}" if c['title'] else ""
        print(f"  {c['stem']:<12} {c['words']:>6,}  {c['scenes']:>6}  {c['status']}{title_part}")
    print(f"\n  Longest:   {longest['stem']} ({longest['words']:,} words)")
    print(f"  Shortest:  {shortest['stem']} ({shortest['words']:,} words)")
    print(f"  Average:   {avg_chapter:,} words/chapter")

    print(f"\nPACING FLAGS")
    if heavy or light:
        for c in heavy:
            pct = int((c['words'] / avg_chapter - 1) * 100)
            print(f"  Heavy: {c['stem']} ({c['words']:,} words — {pct}% above average)")
        for c in light:
            pct = int((1 - c['words'] / avg_chapter) * 100)
            print(f"  Light: {c['stem']} ({c['words']:,} words — {pct}% below average)")
    else:
        print("  None — chapter lengths are within normal range")

    print(f"\nSCENE STRUCTURE")
    print(f"  Total scenes:         {total_scenes}")
    avg_sc = round(total_scenes / n_chapters, 1) if n_chapters else 0
    print(f"  Avg per chapter:      {avg_sc}")
    print(f"  Avg scene length:     {avg_scene:,} words")

    if all_pov:
        print(f"\nPOV DISTRIBUTION")
        for pov, count in all_pov.most_common():
            pct = int(count / total_scenes * 100) if total_scenes else 0
            print(f"  {pov:<30} {count} scenes ({pct}%)")

    if all_characters:
        print(f"\nCHARACTER LOAD")
        unique = len(all_characters)
        print(f"  Unique characters:    {unique}")
        top = all_characters.most_common(1)[0]
        print(f"  Most active:          {top[0]} ({top[1]} scenes)")
        once = [c for c, n in all_characters.items() if n == 1]
        if once:
            print(f"  Appeared once:        {', '.join(once)}")
        if character_pairs:
            print(f"  Top pairings:")
            for pair, cnt in character_pairs.most_common(3):
                print(f"    {pair[0]} + {pair[1]}: {cnt} scenes together")

    if projection:
        print(projection)

    print(f"\nWRITING VELOCITY")
    print(velocity_note)
    if days_to_80k:
        print(days_to_80k)

    print()


if __name__ == "__main__":
    main()
