# Skill: ipa-phonetics

## Overview

This skill provides a streamlined approach to fetching IPA (International Phonetic Alphabet) phonetic transcriptions for English words using the `phonetize` CLI tool.

## Tool Description

The `phonetize` command-line tool accepts a single word as an argument and outputs its IPA phonetic transcription to stdout.

## Usage

### Single Word

```bash
phonetize <word>
```

**Example:**
```bash
phonetize hello
# Output: /həˈloʊ/

phonetize ambiguity
# Output: /ˌæm.bɪˈɡjuː.ə.ti/
```

## Best Practices

1. **Process multiple words in parallel** - When fetching pronunciations for multiple vocabulary words, make concurrent `phonetize` calls to improve efficiency.

2. **Handle missing pronunciations** - Some words (especially proper nouns, technical terms, or very rare words) may not have IPA transcriptions available. The tool will exit with a non-zero status or print an empty/placeholder response.

3. **Cache results** - For batch operations on vocabulary lists, consider storing results to avoid repeated lookups.

4. **Format consistently** - The tool returns IPA in standard format with `/` delimiters. Use these directly in markdown frontmatter or Anki fields.

## Integration Examples

### Fetch Single Pronunciation

```bash
PRONUNCIATION=$(phonetize ephemeral)
echo "Pronunciation: $PRONUNCIATION"
# Output: Pronunciation: /ɪˈfem.ər.əl/
```

### Fetch Multiple Pronunciations (Parallel)

```bash
words=("ambivalence" "confound" "draconian")
for word in "${words[@]}"; do
  phonetize "$word" &
done
wait
```

### Use in SAT Vocabulary Workflow

When creating Anki notes for SAT vocabulary words:

1. Read vocabulary word from markdown file
2. Fetch pronunciation: `phonetize <word>`
3. Store in frontmatter: `pronunciation: <output>`
4. Create Anki note via API

## Error Handling

- If the word is not found, the tool may return nothing or an error message
- Always verify output before using in production workflows
- Consider fallback to manual entry or alternative sources for missing pronunciations

## Related Skills

This skill is designed to work with the SAT vocabulary export workflow:

- **`list-anki-pending`** - Lists markdown files with `anki_synced: false` to identify which words need pronunciations and Anki export.
- **`sat-vocab-guide`** - Guide for creating SAT vocabulary Anki notes using the "SAT Word" model, which consume these IPA pronunciations.

### Typical Workflow

When preparing SAT vocabulary words for Anki export:

1. **Use `list-anki-pending`** to get pending vocabulary files
2. **Use this `ipa-phonetics`** (via `phonetize` command) to fetch IPA pronunciations for each pending word
3. **Use `sat-vocab-guide`** to understand how to format and add notes to Anki via API

Example:
```bash
# Get pronunciation for a pending word
pronunciation=$(phonetize "ephemeral")
# Store in frontmatter: pronunciation: /ɪˈfem.ər.əl/
```

See also: `/export-pending-sat` slash command for the complete automated workflow.

## Technical Notes

- The tool queries Cambridge Dictionary internally (similar to web fetch approach)
- Returns American English IPA by default
- Output is plain text without additional formatting
- Much more token-efficient than parsing full HTML pages

## Installation

Ensure `phonetize` is installed and available in PATH:

```bash
which phonetize
# Should return path to executable
```

If not installed, check your local tools directory or install from source.
