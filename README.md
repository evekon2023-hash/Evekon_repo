# Evekon_repo

First test repo

---

## English Grammar Utility

`src/grammar.py` provides a pure-Python grammar knowledge helper — no
third-party dependencies required.

### Features

| Feature | Description |
|---|---|
| **Parts of speech** | Identify nouns, verbs, adjectives, adverbs, pronouns, prepositions, conjunctions, and interjections |
| **Tense detection** | Detect past, present, or future tense from a sentence |
| **Sentence classification** | Label a sentence as declarative, interrogative, imperative, or exclamatory |
| **Grammar rules reference** | Look up explanations for 10 common grammar rules |
| **Common-mistakes checker** | Flag 10 frequently confused word pairs (their/there/they're, your/you're, its/it's, affect/effect, then/than, …) |
| **Pluralization** | Convert singular nouns to plural, covering regular rules and 40+ irregular forms |
| **Article suggestion** | Choose the correct indefinite article ("a" or "an") based on phonetic word start |

### Quick Start

```python
from src.grammar import GrammarHelper, GRAMMAR_RULES

gh = GrammarHelper()

# Parts of speech
pos = gh.identify_parts_of_speech("The quick brown fox jumps over the lazy dog")
print(pos["nouns"])       # ['fox', 'dog']
print(pos["adjectives"])  # ['quick', 'brown', 'lazy']

# Tense detection
print(gh.detect_tense("She walked to school yesterday."))   # "past"
print(gh.detect_tense("He is reading a book now."))         # "present"
print(gh.detect_tense("They will travel tomorrow."))        # "future"

# Sentence classification
print(gh.classify_sentence("The sky is blue."))    # "declarative"
print(gh.classify_sentence("What time is it?"))   # "interrogative"
print(gh.classify_sentence("Come here now!"))      # "exclamatory"
print(gh.classify_sentence("Please sit down."))   # "imperative"

# Grammar rule lookup
print(gh.get_grammar_rule("subject_verb_agreement"))
print(gh.list_grammar_rules())  # sorted list of all rule names

# Common-mistakes checker
print(gh.check_common_mistakes("Their going to the store."))
# ["Possible misuse of 'their'. Did you mean 'there' or 'they're'?"]

# Pluralization
print(gh.pluralize("city"))       # "cities"
print(gh.pluralize("child"))      # "children"
print(gh.pluralize("tomato"))     # "tomatoes"
print(gh.pluralize("photo"))      # "photos"

# Article suggestion
print(gh.suggest_article("apple"))       # "an"
print(gh.suggest_article("university"))  # "a"
print(gh.suggest_article("hour"))        # "an"
```

### Running the Tests

```bash
python -m unittest discover -s tests -v
```
