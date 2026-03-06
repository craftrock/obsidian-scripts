# Skill: list-anki-pending

## Overview

Tool for listing markdown files that need to be synced to Anki (those with `anki_synced: false` in YAML frontmatter).

## Tool: `list-anki-pending`

Located at: `.agents/skills/list-anki-pending/list-anki-pending`

### Usage

```bash
list-anki-pending [DIRECTORY]
```

**Arguments:**
- `DIRECTORY` - Directory to scan (optional, defaults to current directory)

**Output:**
- File paths relative to current working directory
- One path per line
- Only `.md` files with `anki_synced: false` in frontmatter

### Examples

```bash
# Scan current directory
list-anki-pending
# Output:
# ./confound.md
# ./draconian.md

# Scan specific directory
list-anki-pending English/Vocabulary/SAT
# Output:
# English/Vocabulary/SAT/confound.md
# English/Vocabulary/SAT/draconian.md
```

### Integration with SAT Vocab Workflow

```bash
# Get all pending words and process them
for file in $(list-anki-pending English/Vocabulary/SAT); do
    word=$(yq -r '.word' "$file")
    pronunciation=$(phonetize "$word")
    # ... create Anki note
done
```

## Requirements

- `yq` - YAML parser (install via: `pip install yq` or `brew install yq`)
- `awk` - Standard Unix tool (usually pre-installed)
- `grep` - Standard Unix tool (usually pre-installed)

## Behavior

- **Non-recursive** - Only scans files in specified directory, not subdirectories
- **Extension filter** - Only processes `.md` files
- **Frontmatter parsing** - Extracts YAML between `---` markers
- **Relative paths** - Output paths are relative to current working directory
- **Error handling** - Silently skips files without proper frontmatter

## Output Format

```
path/to/file1.md
path/to/file2.md
path/to/file3.md
```

## Related Skills

This skill is part of the SAT vocabulary export workflow and is designed to work with:

- **`ipa-phonetics`** - Fetches IPA phonetic transcriptions for English words. Use this to populate the `pronunciation` field before adding notes to Anki.
- **`sat-vocab-guide`** - Complete guide for creating SAT vocabulary Anki notes using the "SAT Word" model. This skill provides the API format and field requirements.

### Typical Workflow

When exporting pending SAT vocabulary words to Anki:

1. **Use this `list-anki-pending`** to identify which words need to be synced
2. **Use `ipa-phonetics`** (via `phonetize` command) to get IPA pronunciations for each word
3. **Use `sat-vocab-guide`** to understand the AnkiConnect API format and create notes with the "SAT Word" model

See also: `/export-pending-sat` slash command for the complete automated workflow.

## Installation

Ensure the script is executable and in PATH:

```bash
chmod +x .agents/skills/list-anki-pending/list-anki-pending
export PATH="$PATH:/path/to/.agents/skills/list-anki-pending"
```

Or create a symlink:

```bash
ln -s /path/to/.agents/skills/list-anki-pending/list-anki-pending ~/.local/bin/list-anki-pending
```
