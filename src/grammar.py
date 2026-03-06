"""
English Grammar Knowledge Utility Module.

Provides tools for parts-of-speech identification, tense detection,
sentence-type classification, grammar-rule lookup, common-mistake checking,
pluralization, and article suggestion.
"""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Tuple


# ---------------------------------------------------------------------------
# Word lists used throughout the module
# ---------------------------------------------------------------------------

_NOUNS: set[str] = {
    "cat", "dog", "house", "car", "book", "city", "country", "man", "woman",
    "child", "teacher", "student", "water", "food", "time", "year", "day",
    "hand", "life", "world", "school", "state", "family", "group", "place",
    "problem", "fact", "idea", "history", "party", "result", "change",
    "morning", "night", "example", "eye", "table", "chair", "door", "room",
    "computer", "phone", "music", "movie", "game", "street", "road", "park",
    "tree", "flower", "air", "fire", "earth", "sky", "sun", "moon", "star",
}

_VERBS: set[str] = {
    "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did",
    "will", "would", "shall", "should", "may", "might", "must", "can", "could",
    "run", "runs", "ran", "walk", "walks", "walked",
    "eat", "eats", "ate", "drink", "drinks", "drank",
    "go", "goes", "went", "come", "comes", "came",
    "say", "says", "said", "see", "sees", "saw",
    "get", "gets", "got", "make", "makes", "made",
    "know", "knows", "knew", "think", "thinks", "thought",
    "take", "takes", "took", "give", "gives", "gave",
    "find", "finds", "found", "tell", "tells", "told",
    "ask", "asks", "asked", "seem", "seems", "seemed",
    "feel", "feels", "felt", "try", "tries", "tried",
    "leave", "leaves", "left", "call", "calls", "called",
    "write", "writes", "wrote", "read", "reads",
    "love", "likes", "want", "wants", "need", "needs",
    "play", "plays", "played", "work", "works", "worked",
    "live", "lives", "lived", "help", "helps", "helped",
    "start", "starts", "started", "show", "shows", "showed",
    "hear", "hears", "heard", "let", "lets",
    "bring", "brings", "brought", "keep", "keeps", "kept",
    "hold", "holds", "held", "turn", "turns", "turned",
    "follow", "follows", "followed", "stop", "stops", "stopped",
    "create", "creates", "created", "move", "moves", "moved",
    "open", "opens", "opened", "close", "closes", "closed",
    "speak", "speaks", "spoke",
}

_ADJECTIVES: set[str] = {
    "good", "new", "first", "last", "long", "great", "little", "own", "old",
    "right", "big", "high", "different", "small", "large", "next", "early",
    "young", "important", "few", "public", "bad", "same", "able", "free",
    "beautiful", "happy", "sad", "angry", "bright", "dark", "fast", "slow",
    "hot", "cold", "hard", "soft", "strong", "weak", "rich", "poor",
    "smart", "clever", "funny", "serious", "nice", "kind", "tall", "short",
    "wide", "narrow", "deep", "shallow", "heavy", "light", "clean", "dirty",
    "fresh", "dry", "wet", "open", "closed", "full", "empty",
}

_ADVERBS: set[str] = {
    "very", "also", "just", "because", "well", "up", "back", "there",
    "only", "so", "out", "still", "then", "more", "now", "even",
    "here", "always", "never", "sometimes", "often", "usually", "already",
    "again", "soon", "quickly", "slowly", "easily", "certainly", "probably",
    "perhaps", "maybe", "almost", "enough", "too", "quite", "rather",
    "forward", "away", "together", "ago", "else", "far", "later",
    "today", "yesterday", "tomorrow",
}

_PRONOUNS: set[str] = {
    "i", "me", "my", "mine", "myself",
    "you", "your", "yours", "yourself",
    "he", "him", "his", "himself",
    "she", "her", "hers", "herself",
    "it", "its", "itself",
    "we", "us", "our", "ours", "ourselves",
    "they", "them", "their", "theirs", "themselves",
    "this", "that", "these", "those",
    "who", "whom", "whose", "which", "what",
    "anyone", "someone", "everyone", "nobody", "somebody", "everybody",
    "nothing", "something", "everything", "anything",
}

_PREPOSITIONS: set[str] = {
    "in", "on", "at", "by", "for", "with", "about", "against", "between",
    "into", "through", "during", "before", "after", "above", "below",
    "from", "up", "down", "to", "of", "off", "over", "under", "again",
    "out", "around", "near", "behind", "beyond", "beside", "among",
    "across", "along", "within", "without", "upon", "toward", "towards",
    "since", "until", "till", "despite", "except", "inside", "outside",
}

_CONJUNCTIONS: set[str] = {
    "and", "but", "or", "nor", "for", "yet", "so",
    "although", "because", "since", "while", "when", "if", "unless",
    "until", "after", "before", "though", "even", "whether", "where",
    "as", "both", "either", "neither", "not", "only", "both",
    "however", "therefore", "moreover", "furthermore", "meanwhile",
}

_INTERJECTIONS: set[str] = {
    "oh", "wow", "hey", "oops", "ouch", "ah", "ugh", "yay", "hurray",
    "alas", "bravo", "hello", "goodbye", "yes", "no", "ok", "okay",
    "well", "hmm", "whoa", "phew", "shh", "ew", "eww",
}

# Past-tense signal words
_PAST_SIGNALS: set[str] = {
    "yesterday", "ago", "last", "previously", "earlier", "once", "before",
    "formerly", "lately", "recently",
}

# Future-tense signal words
_FUTURE_SIGNALS: set[str] = {
    "tomorrow", "soon", "later", "next", "will", "shall", "going",
    "eventually", "shortly", "upcoming",
}

# Irregular plurals: singular -> plural
_IRREGULAR_PLURALS: Dict[str, str] = {
    "man": "men",
    "woman": "women",
    "child": "children",
    "tooth": "teeth",
    "foot": "feet",
    "goose": "geese",
    "mouse": "mice",
    "louse": "lice",
    "ox": "oxen",
    "leaf": "leaves",
    "knife": "knives",
    "wife": "wives",
    "life": "lives",
    "half": "halves",
    "self": "selves",
    "elf": "elves",
    "loaf": "loaves",
    "wolf": "wolves",
    "cactus": "cacti",
    "focus": "foci",
    "fungus": "fungi",
    "nucleus": "nuclei",
    "syllabus": "syllabi",
    "analysis": "analyses",
    "basis": "bases",
    "crisis": "crises",
    "thesis": "theses",
    "phenomenon": "phenomena",
    "criterion": "criteria",
    "datum": "data",
    "medium": "media",
    "bacterium": "bacteria",
    "alumnus": "alumni",
    "person": "people",
    "fish": "fish",
    "sheep": "sheep",
    "deer": "deer",
    "series": "series",
    "species": "species",
    "aircraft": "aircraft",
    "spacecraft": "spacecraft",
}

# Words that start with vowel *sounds* (for article suggestion)
_VOWEL_SOUNDS: Tuple[str, ...] = ("a", "e", "i", "o", "u")

# Words that begin with a vowel letter but have a consonant sound
_CONSONANT_SOUND_EXCEPTIONS: set[str] = {
    "university", "unique", "union", "unit", "uniform", "unicorn",
    "user", "usual", "useful", "usage", "euro", "eucalyptus", "eulogy",
    "euphoria", "european", "ewe", "once", "one",
}

# Words that begin with a consonant letter but have a vowel sound
_VOWEL_SOUND_EXCEPTIONS: set[str] = {
    "hour", "honest", "honor", "heir", "honorable", "hourly",
}

# Grammar rules reference dictionary
GRAMMAR_RULES: Dict[str, str] = {
    "subject_verb_agreement": (
        "The subject and verb must agree in number. "
        "A singular subject takes a singular verb (e.g., 'She runs'), "
        "while a plural subject takes a plural verb (e.g., 'They run')."
    ),
    "article_usage": (
        "Use 'a' before words that begin with a consonant sound (e.g., 'a cat'). "
        "Use 'an' before words that begin with a vowel sound (e.g., 'an apple'). "
        "Use 'the' for specific nouns already known to the reader."
    ),
    "plural_rules": (
        "Most nouns add -s to form the plural (e.g., cat → cats). "
        "Nouns ending in -s, -sh, -ch, -x, or -z add -es (e.g., box → boxes). "
        "Nouns ending in consonant + y change -y to -ies (e.g., city → cities). "
        "Some nouns have irregular plurals (e.g., man → men, child → children)."
    ),
    "comma_usage": (
        "Use a comma before coordinating conjunctions (and, but, or) in compound sentences. "
        "Use commas to separate items in a list. "
        "Use a comma after introductory phrases."
    ),
    "apostrophe_usage": (
        "Use an apostrophe to form contractions (e.g., it's = it is). "
        "Use an apostrophe + s to show possession for singular nouns (e.g., the cat's toy). "
        "Do NOT use an apostrophe for plural nouns unless showing possession."
    ),
    "pronoun_case": (
        "Use subject pronouns (I, he, she, we, they) as the subject of a sentence. "
        "Use object pronouns (me, him, her, us, them) as the object of a verb or preposition."
    ),
    "double_negative": (
        "Avoid double negatives in standard English. "
        "Use 'I don't know anything' instead of 'I don't know nothing'."
    ),
    "passive_vs_active_voice": (
        "Active voice: the subject performs the action (e.g., 'The dog bit the man'). "
        "Passive voice: the subject receives the action (e.g., 'The man was bitten by the dog'). "
        "Prefer active voice for clearer, more direct writing."
    ),
    "sentence_fragments": (
        "A sentence fragment lacks a subject or a verb, or does not express a complete thought. "
        "Ensure every sentence has a subject and a verb and expresses a complete idea."
    ),
    "run_on_sentences": (
        "A run-on sentence joins two independent clauses without proper punctuation or a conjunction. "
        "Use a period, semicolon, or a coordinating conjunction to separate the clauses."
    ),
}


class GrammarHelper:
    """
    A comprehensive English grammar utility.

    Provides methods for parts-of-speech identification, tense detection,
    sentence-type classification, common-mistake checking, pluralization,
    and article suggestion, as well as a reference dictionary of grammar rules.

    Example usage::

        from src.grammar import GrammarHelper

        gh = GrammarHelper()
        print(gh.identify_parts_of_speech("The quick brown fox"))
        print(gh.detect_tense("She will go to school tomorrow."))
        print(gh.classify_sentence("What time is it?"))
        print(gh.check_common_mistakes("Their going to the store."))
        print(gh.pluralize("child"))
        print(gh.suggest_article("apple"))
    """

    # ------------------------------------------------------------------
    # Parts of speech
    # ------------------------------------------------------------------

    def identify_parts_of_speech(self, text: str) -> Dict[str, List[str]]:
        """
        Identify the parts of speech for every word in *text*.

        Words can belong to more than one category (e.g., a word may be
        classified as both a preposition and a conjunction).

        Args:
            text: A word, phrase, or sentence to analyze.

        Returns:
            A dictionary mapping each part-of-speech label to the list of
            matching words found in *text*.  Keys present are:
            ``"nouns"``, ``"verbs"``, ``"adjectives"``, ``"adverbs"``,
            ``"pronouns"``, ``"prepositions"``, ``"conjunctions"``,
            ``"interjections"``, and ``"unknown"``.
        """
        words = re.findall(r"[a-zA-Z']+", text.lower())
        result: Dict[str, List[str]] = {
            "nouns": [],
            "verbs": [],
            "adjectives": [],
            "adverbs": [],
            "pronouns": [],
            "prepositions": [],
            "conjunctions": [],
            "interjections": [],
            "unknown": [],
        }

        for word in words:
            classified = False
            if word in _NOUNS:
                result["nouns"].append(word)
                classified = True
            if word in _VERBS:
                result["verbs"].append(word)
                classified = True
            if word in _ADJECTIVES:
                result["adjectives"].append(word)
                classified = True
            if word in _ADVERBS:
                result["adverbs"].append(word)
                classified = True
            if word in _PRONOUNS:
                result["pronouns"].append(word)
                classified = True
            if word in _PREPOSITIONS:
                result["prepositions"].append(word)
                classified = True
            if word in _CONJUNCTIONS:
                result["conjunctions"].append(word)
                classified = True
            if word in _INTERJECTIONS:
                result["interjections"].append(word)
                classified = True
            if not classified:
                result["unknown"].append(word)

        return result

    # ------------------------------------------------------------------
    # Tense detection
    # ------------------------------------------------------------------

    def detect_tense(self, sentence: str) -> str:
        """
        Detect the predominant tense of *sentence*.

        The detection uses a combination of auxiliary verbs, temporal signal
        words, and common verb patterns (past-tense ``-ed`` endings, present
        continuous ``-ing``, etc.).

        Args:
            sentence: The sentence to analyse.

        Returns:
            One of ``"past"``, ``"present"``, or ``"future"``.
        """
        words = re.findall(r"[a-zA-Z']+", sentence.lower())
        word_set = set(words)

        # Future indicators take priority
        future_score = 0
        if "will" in word_set or "shall" in word_set:
            future_score += 3
        if "going" in word_set and "to" in word_set:
            future_score += 2
        future_score += sum(1 for w in words if w in _FUTURE_SIGNALS)

        # Past indicators
        past_score = 0
        past_score += sum(1 for w in words if w in _PAST_SIGNALS)
        # Verbs ending in -ed are typically past tense
        past_score += sum(
            2 for w in words
            if w.endswith("ed") and len(w) > 3 and w not in _ADJECTIVES
        )
        # Irregular past forms that live in the verb set
        irregular_past = {
            "was", "were", "had", "did", "went", "came", "saw",
            "got", "made", "knew", "thought", "took", "gave", "found",
            "told", "felt", "left", "called", "wrote", "read",
            "ran", "ate", "drank", "spoke", "brought", "kept",
            "held", "heard",
        }
        past_score += sum(2 for w in words if w in irregular_past)

        # Present indicators
        present_score = 0
        present_words = {
            "am", "is", "are", "have", "has", "do", "does",
            "today", "now", "currently",
        }
        present_score += sum(2 for w in words if w in present_words)
        # Verbs ending in -ing suggest present continuous
        present_score += sum(
            1 for w in words if w.endswith("ing") and len(w) > 4
        )
        # Third-person singular present (-s endings that are not irregular past)
        present_score += sum(
            1 for w in words
            if w.endswith("s") and len(w) > 3 and w not in irregular_past
            and w in _VERBS
        )

        scores = {"future": future_score, "past": past_score, "present": present_score}
        return max(scores, key=lambda k: scores[k])

    # ------------------------------------------------------------------
    # Sentence type classification
    # ------------------------------------------------------------------

    def classify_sentence(self, sentence: str) -> str:
        """
        Classify the type of *sentence*.

        Args:
            sentence: The sentence to classify (punctuation is used as a
                strong signal).

        Returns:
            One of:

            * ``"exclamatory"``  – ends with ``!``
            * ``"interrogative"`` – ends with ``?``
            * ``"imperative"``   – starts with a base-form verb or a
              word like *please*
            * ``"declarative"``  – everything else
        """
        stripped = sentence.strip()
        if not stripped:
            return "declarative"

        if stripped.endswith("!"):
            return "exclamatory"

        if stripped.endswith("?"):
            return "interrogative"

        # Imperative: starts with a verb in base form or "please"
        first_word = re.split(r"\W+", stripped)[0].lower()
        imperative_starters = {
            "please", "do", "don't", "stop", "go", "come", "run", "walk",
            "sit", "stand", "look", "listen", "read", "write", "be", "have",
            "make", "take", "give", "put", "let", "keep", "try", "remember",
            "forget", "open", "close", "start", "finish", "help", "tell",
            "show", "bring", "call", "ask", "find", "use", "turn", "move",
            "clean", "wash", "eat", "drink", "sleep", "wake", "think",
        }
        if first_word in imperative_starters:
            return "imperative"

        return "declarative"

    # ------------------------------------------------------------------
    # Grammar rules reference
    # ------------------------------------------------------------------

    def get_grammar_rule(self, rule_name: str) -> Optional[str]:
        """
        Return the explanation for a named grammar rule.

        Args:
            rule_name: Key of the rule in :data:`GRAMMAR_RULES`
                (e.g. ``"subject_verb_agreement"``).

        Returns:
            The rule explanation string, or ``None`` if *rule_name* is not
            found.
        """
        return GRAMMAR_RULES.get(rule_name)

    def list_grammar_rules(self) -> List[str]:
        """
        Return the names of all available grammar rules.

        Returns:
            A sorted list of rule name strings.
        """
        return sorted(GRAMMAR_RULES.keys())

    # ------------------------------------------------------------------
    # Common mistakes checker
    # ------------------------------------------------------------------

    def check_common_mistakes(self, text: str) -> List[str]:
        """
        Detect common English grammar mistakes in *text*.

        Checks for the following confusion pairs / triples:

        * ``their`` / ``there`` / ``they're``
        * ``your`` / ``you're``
        * ``its`` / ``it's``
        * ``affect`` / ``effect``
        * ``then`` / ``than``
        * ``loose`` / ``lose``
        * ``whose`` / ``who's``
        * ``to`` / ``too`` / ``two``
        * ``weather`` / ``whether``
        * ``accept`` / ``except``

        The check is heuristic and context-aware: it only flags tokens where
        the surrounding context suggests the *other* word is more appropriate.

        Args:
            text: The text to check.

        Returns:
            A list of human-readable warning strings.  An empty list means
            no potential mistakes were detected.
        """
        warnings: List[str] = []
        sentences = re.split(r"(?<=[.!?])\s+", text.strip())

        for sentence in sentences:
            words = re.findall(r"[a-zA-Z']+", sentence.lower())
            word_set = set(words)

            # their / there / they're
            if "their" in word_set:
                # "their" should precede a noun (possessive); flag if followed by a verb
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\btheir\b\s+(?:is|are|was|were|will|going|coming|being)",
                        "Possible misuse of 'their'. Did you mean 'there' or 'they're'?",
                    )
                )
            if "there" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bthere\b\s+(?:car|house|dog|cat|book|bag|phone|friend|family|team|own)",
                        "Possible misuse of 'there'. Did you mean 'their'?",
                    )
                )
            if "they're" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bthey're\b\s+(?:car|house|dog|cat|book|bag|phone|friend|family|team|own)",
                        "Possible misuse of 'they're'. Did you mean 'their'?",
                    )
                )

            # your / you're
            if "your" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\byour\b\s+(?:welcome|right|wrong|correct|kidding|joking|lying|saying|going|coming|doing|being|getting|trying|playing|working|running|eating)",
                        "Possible misuse of 'your'. Did you mean 'you're'?",
                    )
                )
            if "you're" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\byou're\b\s+(?:house|car|dog|cat|book|bag|phone|friend|family|name|job|money|time|idea|problem|fault|turn|choice|decision|responsibility)",
                        "Possible misuse of 'you're'. Did you mean 'your'?",
                    )
                )

            # its / it's
            if "its" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bits\b\s+(?:a|an|the|going|been|not|very|so|too|quite|rather|never|always|just|also|here|there)\b",
                        "Possible misuse of 'its'. Did you mean 'it\\'s'?",
                    )
                )
            if "it's" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bit's\b\s+(?:own|color|colour|shape|size|name|value|purpose|meaning|origin|nature|form|part|role|function|tail|head|leg|wing|body|smell|sound)",
                        "Possible misuse of 'it\\'s'. Did you mean 'its'?",
                    )
                )

            # affect / effect
            if "affect" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"(?:the|an|a|any|no|this|that|its|their|our|your|his|her)\s+affect\b",
                        "Possible misuse of 'affect'. Did you mean 'effect' (noun)?",
                    )
                )
            if "effect" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"(?:will|can|may|might|could|should|would|to|not)\s+effect\b(?!\s+(?:a|an|the)\b)",
                        "Possible misuse of 'effect'. Did you mean 'affect' (verb)?",
                    )
                )

            # then / than
            if "then" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\b(?:more|less|better|worse|greater|smaller|faster|slower|bigger|taller|older|younger|richer|higher|lower|rather)\b.*\bthen\b",
                        "Possible misuse of 'then'. Did you mean 'than' (comparison)?",
                    )
                )
            if "than" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bif\b.+\bthan\b",
                        "Possible misuse of 'than'. Did you mean 'then' (sequence)?",
                    )
                )

            # loose / lose
            if "loose" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\b(?:will|might|could|may|can|don't|didn't|won't|can't|shouldn't)\s+loose\b",
                        "Possible misuse of 'loose'. Did you mean 'lose'?",
                    )
                )

            # whose / who's
            if "whose" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bwhose\s+(?:there|here|going|coming|doing|saying|responsible|ready|available|right|wrong|correct)\b",
                        "Possible misuse of 'whose'. Did you mean 'who\\'s' (who is)?",
                    )
                )

            # to / too
            if "to" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\b(?:me|you|him|her|us|them)\s+to\s*[,.]",
                        "Possible misuse of 'to'. Did you mean 'too' (also/excessively)?",
                    )
                )

            # weather / whether
            if "weather" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\bweather\s+(?:or not|you|he|she|it|we|they|I|this|that)\b",
                        "Possible misuse of 'weather'. Did you mean 'whether'?",
                    )
                )

            # accept / except
            if "except" in word_set:
                warnings.extend(
                    self._check_context(
                        sentence,
                        r"\b(?:please|kindly|must|should|will|can|would|could|may)\s+except\b",
                        "Possible misuse of 'except'. Did you mean 'accept'?",
                    )
                )

        return warnings

    @staticmethod
    def _check_context(sentence: str, pattern: str, message: str) -> List[str]:
        """
        Return *message* in a list if *pattern* matches in *sentence*.

        Args:
            sentence: Text to search within.
            pattern: Regular-expression pattern to look for.
            message: Warning message to return on a match.

        Returns:
            A list containing *message* if the pattern matched, else ``[]``.
        """
        if re.search(pattern, sentence, re.IGNORECASE):
            return [message]
        return []

    # ------------------------------------------------------------------
    # Pluralization
    # ------------------------------------------------------------------

    def pluralize(self, noun: str) -> str:
        """
        Convert a singular *noun* to its plural form.

        Rules applied (in order):

        1. Irregular plurals from the built-in table.
        2. Nouns ending in *-s*, *-sh*, *-ch*, *-x*, or *-z* → add *-es*.
        3. Nouns ending in consonant + *-y* → change *-y* to *-ies*.
        4. Nouns ending in *-fe* → change *-fe* to *-ves*.
        5. Nouns ending in *-f* (non-irregular) → change *-f* to *-ves*.
        6. Nouns ending in *-o* preceded by a consonant → add *-es*
           (with exceptions such as *photo*, *piano*, *radio*).
        7. Default: add *-s*.

        Args:
            noun: The singular noun to pluralize.

        Returns:
            The plural form of *noun*.
        """
        lower = noun.lower()

        # 1. Irregular plurals
        if lower in _IRREGULAR_PLURALS:
            plural = _IRREGULAR_PLURALS[lower]
            # Preserve original capitalization (title case or all caps)
            if noun.isupper():
                return plural.upper()
            if noun.istitle():
                return plural.title()
            return plural

        # 2. Ends in -s, -sh, -ch, -x, -z
        if re.search(r"(s|sh|ch|x|z)$", lower):
            return noun + "es"

        # 3. Consonant + y → -ies
        if re.search(r"[^aeiou]y$", lower):
            return noun[:-1] + "ies"

        # 4. Ends in -fe → -ves
        if lower.endswith("fe"):
            return noun[:-2] + "ves"

        # 5. Ends in -f (not already handled as irregular) → -ves
        if lower.endswith("f") and lower not in _IRREGULAR_PLURALS:
            return noun[:-1] + "ves"

        # 6. Ends in consonant + o → -oes (with exceptions)
        _o_exceptions = {
            "photo", "piano", "radio", "studio", "video", "scenario",
            "embryo", "zoo", "portfolio", "ratio", "stereo", "casino",
            "metro", "auto", "memo",
        }
        if re.search(r"[^aeiou]o$", lower) and lower not in _o_exceptions:
            return noun + "es"

        # 7. Default
        return noun + "s"

    # ------------------------------------------------------------------
    # Article suggestion
    # ------------------------------------------------------------------

    def suggest_article(self, word: str) -> str:
        """
        Suggest the correct indefinite article (``"a"`` or ``"an"``) for *word*.

        The decision is based on the *phonetic* first sound of *word*:

        * Use ``"an"`` when *word* begins with a vowel sound.
        * Use ``"a"`` when *word* begins with a consonant sound.

        Special cases handled include *hour*, *honest*, *university*,
        *unique*, etc.

        Args:
            word: The word that would follow the article.

        Returns:
            ``"a"`` or ``"an"``.
        """
        lower = word.lower().strip()
        if not lower:
            return "a"

        # Words with consonant sounds despite a vowel letter
        if lower in _CONSONANT_SOUND_EXCEPTIONS:
            return "a"

        # Words with vowel sounds despite a consonant letter
        if lower in _VOWEL_SOUND_EXCEPTIONS:
            return "an"

        # General rule: vowel-letter start → "an"
        if lower[0] in _VOWEL_SOUNDS:
            return "an"

        return "a"
