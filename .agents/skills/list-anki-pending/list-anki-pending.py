#!/usr/bin/env python3
"""
list-anki-pending: Fast Python implementation
Lists markdown files with anki_synced: false in YAML frontmatter

Usage: list-anki-pending [DIRECTORY]
  DIRECTORY: Directory to scan (default: current directory)

Output: File paths of .md files with anki_synced: false
"""

import sys
import re
from pathlib import Path

# Regex to match anki_synced: false in frontmatter
ANKI_SYNCED_PATTERN = re.compile(r'^anki_synced:\s*false\s*$', re.MULTILINE | re.IGNORECASE)
FRONTMATTER_END = re.compile(r'^---\s*$')


def has_anki_synced_false(filepath: Path) -> bool:
    """Check if file has anki_synced: false in its frontmatter."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            # Check if file starts with frontmatter
            first_line = f.readline()
            if first_line.strip() != '---':
                return False
            
            # Read frontmatter lines only (stop at second ---)
            frontmatter_lines = []
            for line in f:
                if FRONTMATTER_END.match(line):
                    break
                frontmatter_lines.append(line)
            
            # Join and search for anki_synced: false
            frontmatter = ''.join(frontmatter_lines)
            return bool(ANKI_SYNCED_PATTERN.search(frontmatter))
            
    except (IOError, UnicodeDecodeError):
        return False


def main():
    # Get directory from args or use current directory
    scan_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
    
    if not scan_dir.exists():
        print(f"Error: Directory not found: {scan_dir}", file=sys.stderr)
        sys.exit(1)
    
    if not scan_dir.is_dir():
        print(f"Error: Not a directory: {scan_dir}", file=sys.stderr)
        sys.exit(1)
    
    # Find all .md files and check them
    for md_file in scan_dir.glob('*.md'):
        if has_anki_synced_false(md_file):
            print(md_file)


if __name__ == '__main__':
    main()
