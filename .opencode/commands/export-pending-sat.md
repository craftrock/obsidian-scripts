---
description: Export pending SAT vocabulary words to Anki
---

# Workflow: Export pending SAT vocabulary words to Anki

This command automates the complete workflow for exporting SAT vocabulary words
that have `anki_synced: false` in their markdown frontmatter to Anki.

## PREREQUISITE SKILLS:
- list-anki-pending: Lists markdown files pending Anki sync
- ipa-phonetics: Fetches IPA phonetic transcriptions via `phonetize`
- sat-vocab-guide: Guide for SAT Vocab Anki note format and API

## WORKFLOW STEPS:
1. Use list-anki-pending to find all SAT vocab files with anki_synced: false
2. For each pending word:
   a. Read word, meaning, and example from markdown frontmatter
   b. Use phonetize to fetch IPA pronunciation
   c. Update markdown file with pronunciation
   d. Format example with word wrapped in [brackets] for concealment
   e. Add note to Anki via AnkiConnect API (model: "SAT Word")
   f. Update markdown file to anki_synced: true

## EXPECTED MARKDOWN FRONTMATTER FORMAT:
```yaml
---
word: <vocabulary-word>
pronunciation: <IPA-transcription>
meaning: <definition>
anki_synced: false
tags:
  - eng/vocab
---
```

## ANKI NOTE FORMAT:
- Deck: "English::Vocab::SAT"
- Model: "SAT Word"
- Fields: Word, Meaning, Example (with [word] brackets), Audio

## IMPLEMENTATION:

When this command is invoked, the agent should:
1. Load the list-anki-pending skill
2. Load the ipa-phonetics skill
3. Load the sat-vocab-guide skill
4. Run list-anki-pending on English/Vocabulary/SAT/ to get pending files
5. For each pending file:
   - Extract word, meaning, and example from frontmatter
   - Use phonetize to get IPA pronunciation
   - Create Anki note via API with model "SAT Word" in deck "English::Vocab::SAT"
   - Update markdown file anki_synced to true and add pronunciation field
