---
name: sat-vocab-guide
description: Complete guide for creating and using the SAT Vocab Anki note type with dual card templates, JavaScript word concealment, and API automation
---

## Overview

This skill provides the complete guide for implementing the **"SAT Word"** Anki note type - a vocabulary learning system with two complementary card types and visual design optimized for SAT preparation.

## When to Use This Skill

Use this skill when you need to:
- Create or modify the SAT Word Anki note type
- Add vocabulary cards via AnkiConnect API
- Understand the card templates and CSS styling
- Troubleshoot issues with word concealment or audio
- Automate bulk imports of vocabulary words

## Related Skills

This skill is designed to work together with:

- **`list-anki-pending`** - Lists markdown files with `anki_synced: false` in YAML frontmatter. Used to identify which SAT vocabulary words need to be exported to Anki.
- **`ipa-phonetics`** - Fetches IPA phonetic transcriptions for English words. Used to populate the `pronunciation` field in markdown frontmatter before creating Anki notes.

### Typical Workflow

When adding pending SAT vocabulary words to Anki:

1. **Use `list-anki-pending`** to get the list of vocabulary files pending sync
2. **Use `ipa-phonetics`** (via `phonetize` command) to fetch IPA pronunciations for each word
3. **Use this `sat-vocab-guide`** to understand how to format and add notes via AnkiConnect API

Example integrated workflow:
```bash
# Get pending words
for file in $(list-anki-pending English/Vocabulary/SAT); do
    word=$(yq -r '.word' "$file")
    meaning=$(yq -r '.meaning' "$file")
    example=$(yq -r '.examples[0]' "$file")
    
    # Get pronunciation
    pronunciation=$(phonetize "$word")
    
    # Update markdown with pronunciation
    yq -i ".pronunciation = \"$pronunciation\"" "$file"
    
    # Add to Anki (see API examples below)
done
```

## Architecture

### Fields (4 total)

| Field | Purpose | Format Example |
|-------|---------|----------------|
| **Word** | The vocabulary word | `innocuous` |
| **Meaning** | Definition(s) | `harmless; inoffensive` |
| **Example** | Sentence with word in **brackets** | `The commercial was criticized for being bland and [innocuous].` |
| **Audio** | Pronunciation file | `[sound:word.mp3]` or empty |

### Card Types

**Card 1: Word → Meaning** (Recognition)
- Front: Word + Example + Audio (auto-plays)
- Back: Front + Meaning revealed
- Color: Blue accents, purple gradient

**Card 2: Meaning → Word** (Recall)
- Front: Meaning + Example with word **concealed** as `______`
- Back: Meaning + Full example + Audio + Word revealed in green
- Color: Red (concealed) → Green (revealed)

## Critical Data Entry Rules

### ⚠️ Bracket Convention (MANDATORY)

**The word in the Example field MUST be wrapped in square brackets: `[word]`**

- This allows JavaScript to find and conceal it in Card 2
- Word inside brackets must match the Word field exactly (case-insensitive)
- **Good**: `The [ephemeral] beauty of the sunset...`
- **Bad**: `The ephemeral beauty...` (won't be concealed!)

### Field Formatting

**Word Field:**
- Enter in **lowercase**
- Single word or hyphenated: `ephemeral`, `state-of-the-art`
- No extra punctuation

**Meaning Field:**
- Use **semicolons** to separate multiple definitions
- Example: `lasting for a very short time; fleeting; transient`

**Audio Field:**
- Format: `[sound:filename.mp3]`
- Leave empty if no audio
- Auto-plays on Card 1 front and Card 2 back

## Card Templates

### Card 1: Word → Meaning

**Front Template:**
```html
<div class="card-container">
  <div class="word-header">{{Word}}</div>
  <div class="example-box">{{Example}}</div>
  <div class="audio-wrapper">{{Audio}}</div>
</div>
```

**Back Template:**
```html
<div class="card-container">
  <div class="word-header">{{Word}}</div>
  <div class="example-box">{{Example}}</div>
  <div class="audio-wrapper">{{Audio}}</div>
  <div class="divider"></div>
  <div class="meaning-reveal">{{Meaning}}</div>
</div>
```

### Card 2: Meaning → Word

**Front Template:**
```html
<div class="card-container reverse">
  <div class="meaning-prompt">{{Meaning}}</div>
  <div class="example-concealed" id="example-concealed">{{Example}}</div>
  <div class="hint-text">What word fits here?</div>
</div>
<script>
(function(){
  var word = "{{Word}}".toLowerCase();
  var el = document.getElementById("example-concealed");
  var html = el.innerHTML;
  html = html.replace(/\[(?:\[)?([^\]]+)(?:\])?\]/gi, function(match, p1){
    if(p1.toLowerCase() === word){
      return "<span class='concealed-word'>______</span>";
    }
    return match;
  });
  el.innerHTML = html;
})();
</script>
```

**Back Template:**
```html
<div class="card-container reverse">
  <div class="meaning-prompt">{{Meaning}}</div>
  <div class="example-reveal">{{Example}}</div>
  <div class="audio-wrapper">{{Audio}}</div>
  <div class="divider"></div>
  <div class="word-reveal">{{Word}}</div>
</div>
```

## CSS Styling

### Key Styles

```css
/* Card Container */
.card-container {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20px;
  box-shadow: 0 10px 25px rgba(0,0,0,0.1);
}

/* Concealed Word */
.concealed-word {
  display: inline-block;
  background: #cbd5e0;
  color: transparent;
  padding: 2px 15px;
  border-radius: 6px;
  margin: 0 3px;
  letter-spacing: 4px;
  font-weight: 600;
}

/* Color System */
.word-header { color: #4a5568; font-size: 48px; }
.word-reveal { color: #48bb78; }  /* Green - success */
.example-box { border-left: 4px solid #4299e1; }  /* Blue */
.example-concealed { border-left: 4px solid #f56565; }  /* Red - warning */
.example-reveal { border-left: 4px solid #48bb78; }  /* Green */
.meaning-prompt { color: #553c9a; border: 2px solid #553c9a; }  /* Purple */
```

### Animations

```css
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes fadeInUp {
  from { opacity: 0; transform: translateY(20px); }
  to { opacity: 1; transform: translateY(0); }
}

.meaning-reveal { animation: fadeIn 0.4s ease-in; }
.word-reveal { animation: fadeInUp 0.5s ease-out; }
```

## API Automation

### Add Single Note

```bash
curl http://localhost:8765 -X POST -d '{
  "action": "addNote",
  "version": 6,
  "params": {
    "note": {
      "deckName": "English::Vocab::SAT",
      "modelName": "SAT Word",
      "fields": {
        "Word": "ephemeral",
        "Meaning": "lasting for a very short time; fleeting; transient",
        "Example": "The beauty of the sunset was [ephemeral], disappearing within minutes.",
        "Audio": "[sound:ephemeral.mp3]"
      },
      "tags": ["vocabulary", "sat-prep"]
    }
  }
}'
```

### Add Multiple Notes

```bash
curl http://localhost:8765 -X POST -d '{
  "action": "addNotes",
  "version": 6,
  "params": {
    "notes": [
      {
        "deckName": "English::Vocab::SAT",
        "modelName": "SAT Word",
        "fields": {
          "Word": "word1",
          "Meaning": "definition1",
          "Example": "Example with [word1].",
          "Audio": ""
        },
        "tags": ["vocabulary"]
      }
    ]
  }
}'
```

### Bulk Import (CSV)

Format: `Word,Meaning,Example,Audio,tags`

```csv
Word,Meaning,Example,Audio,tags
ephemeral,lasting for a very short time,"The [ephemeral] beauty...",[sound:ephemeral.mp3],vocabulary
```

## Example Notes

```
Word: ephemeral
Meaning: lasting for a very short time; fleeting; transient
Example: The beauty of the sunset was [ephemeral], disappearing within minutes.
Audio: [sound:ephemeral.mp3]
```

```
Word: innocuous
Meaning: harmless; inoffensive; not harmful or offensive
Example: The commercial was criticized for being bland and [innocuous].
Audio: 
```

```
Word: serendipity
Meaning: the occurrence of events by chance in a happy way
Example: Meeting my partner at that coffee shop was pure [serendipity].
Audio: [sound:serendipity.mp3]
```

## Troubleshooting

### Word Not Being Concealed (Card 2)
- **Verify brackets**: Word must be wrapped in `[word]` in Example field
- **Check case**: Matching is case-insensitive but spelling must match
- **Debug**: Open card in review, press Ctrl+Shift+; for console

### Audio Not Playing
- **File location**: Must be in Anki's media folder
- **Format**: Use `[sound:filename.mp3]` not just filename
- **Test**: Use Anki's internal audio player

### Cards Not Generating
- Check both templates have valid HTML (no unclosed tags)
- Run: Tools → Check Database
- Each note creates 2 cards automatically

## Best Practices

### Data Quality
1. **One definition per note** - Don't cram multiple meanings
2. **Diverse examples** - Use different contexts (academic, casual, professional)
3. **Consistent audio** - Same voice/speaker for all words
4. **Tag organization** - Use `sat-prep`, `common-words`, `difficult`

### Study Strategy
1. **Daily reviews**: 20-50 words per day
2. **New cards**: 10-15 max per day
3. **Focus on Card 2**: Meaning→Word is harder - prioritize these
4. **Audio always on**: Listen even when you know the word

## Configuration Verification

```bash
# Verify fields
curl http://localhost:8765 -X POST -d '{
  "action": "modelFieldNames",
  "version": 6,
  "params": {"modelName": "SAT Vocab"}
}'

# Check templates
curl http://localhost:8765 -X POST -d '{
  "action": "modelTemplates",
  "version": 6,
  "params": {"modelName": "SAT Vocab"}
}'

# Get CSS
curl http://localhost:8765 -X POST -d '{
  "action": "modelStyling",
  "version": 6,
  "params": {"modelName": "SAT Vocab"}
}'
```

## Key Takeaways

- ✅ **Two cards per note**: Recognition (Word→Meaning) + Recall (Meaning→Word)
- ✅ **Bracket convention**: Always wrap word in `[brackets]` in Example field
- ✅ **Audio timing**: Card 1 front (listening) + Card 2 back (reward)
- ✅ **Color coding**: Blue (info) → Red (warning/concealed) → Green (success)
- ✅ **Full API support**: Automate with AnkiConnect

**Remember**: The magic happens when you wrap vocabulary words in brackets `[like-this]` in the Example field!
