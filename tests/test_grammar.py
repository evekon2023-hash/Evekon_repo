"""Unit tests for the English grammar utility module (src/grammar.py)."""

import unittest

from src.grammar import GrammarHelper, GRAMMAR_RULES


class TestPartsOfSpeech(unittest.TestCase):
    """Tests for GrammarHelper.identify_parts_of_speech."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    def test_nouns_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("The cat sat on the table")
        self.assertIn("cat", result["nouns"])
        self.assertIn("table", result["nouns"])

    def test_verbs_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("She runs and walks every day")
        self.assertIn("runs", result["verbs"])
        self.assertIn("walks", result["verbs"])

    def test_adjectives_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("The big happy dog")
        self.assertIn("big", result["adjectives"])
        self.assertIn("happy", result["adjectives"])

    def test_adverbs_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("She runs very quickly")
        self.assertIn("very", result["adverbs"])

    def test_pronouns_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("I gave her the book")
        self.assertIn("i", result["pronouns"])
        self.assertIn("her", result["pronouns"])

    def test_prepositions_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("The cat sat on the mat")
        self.assertIn("on", result["prepositions"])

    def test_conjunctions_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("She sings and dances")
        self.assertIn("and", result["conjunctions"])

    def test_interjections_detected(self) -> None:
        result = self.gh.identify_parts_of_speech("Wow that was amazing")
        self.assertIn("wow", result["interjections"])

    def test_unknown_words(self) -> None:
        result = self.gh.identify_parts_of_speech("Zxqwerty blargh")
        self.assertIn("zxqwerty", result["unknown"])
        self.assertIn("blargh", result["unknown"])

    def test_empty_string(self) -> None:
        result = self.gh.identify_parts_of_speech("")
        for category in result.values():
            self.assertEqual(category, [])

    def test_all_keys_present(self) -> None:
        result = self.gh.identify_parts_of_speech("Hello world")
        expected_keys = {
            "nouns", "verbs", "adjectives", "adverbs",
            "pronouns", "prepositions", "conjunctions",
            "interjections", "unknown",
        }
        self.assertEqual(set(result.keys()), expected_keys)

    def test_case_insensitive(self) -> None:
        result = self.gh.identify_parts_of_speech("CAT DOG")
        self.assertIn("cat", result["nouns"])
        self.assertIn("dog", result["nouns"])


class TestTenseDetection(unittest.TestCase):
    """Tests for GrammarHelper.detect_tense."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    def test_future_with_will(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("She will go to the store."), "future"
        )

    def test_future_with_going_to(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("I am going to travel tomorrow."), "future"
        )

    def test_past_with_ed(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("She walked to school yesterday."), "past"
        )

    def test_past_irregular(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("He went to the market."), "past"
        )

    def test_past_signal_word(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("I saw him yesterday."), "past"
        )

    def test_present_with_is(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("She is reading a book now."), "present"
        )

    def test_present_with_am(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("I am learning Python today."), "present"
        )

    def test_present_third_person(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("He runs every morning."), "present"
        )

    def test_future_signal_word(self) -> None:
        self.assertEqual(
            self.gh.detect_tense("We will meet next week."), "future"
        )


class TestSentenceClassification(unittest.TestCase):
    """Tests for GrammarHelper.classify_sentence."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    def test_declarative(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("The sky is blue."), "declarative"
        )

    def test_interrogative_question_mark(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("What time is it?"), "interrogative"
        )

    def test_exclamatory(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("That is amazing!"), "exclamatory"
        )

    def test_imperative_please(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("Please close the door."), "imperative"
        )

    def test_imperative_verb(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("Run as fast as you can."), "imperative"
        )

    def test_imperative_stop(self) -> None:
        self.assertEqual(
            self.gh.classify_sentence("Stop making noise."), "imperative"
        )

    def test_empty_string(self) -> None:
        self.assertEqual(self.gh.classify_sentence(""), "declarative")

    def test_exclamatory_overrides_imperative(self) -> None:
        # "!" takes priority
        self.assertEqual(
            self.gh.classify_sentence("Stop right now!"), "exclamatory"
        )


class TestGrammarRules(unittest.TestCase):
    """Tests for grammar rule lookup."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    def test_known_rule_returned(self) -> None:
        rule = self.gh.get_grammar_rule("subject_verb_agreement")
        self.assertIsNotNone(rule)
        self.assertIsInstance(rule, str)
        self.assertGreater(len(rule), 10)

    def test_unknown_rule_returns_none(self) -> None:
        self.assertIsNone(self.gh.get_grammar_rule("nonexistent_rule_xyz"))

    def test_list_grammar_rules_sorted(self) -> None:
        rules = self.gh.list_grammar_rules()
        self.assertEqual(rules, sorted(rules))

    def test_grammar_rules_dict_has_expected_keys(self) -> None:
        expected = {
            "subject_verb_agreement",
            "article_usage",
            "plural_rules",
            "comma_usage",
            "apostrophe_usage",
            "pronoun_case",
            "double_negative",
            "passive_vs_active_voice",
            "sentence_fragments",
            "run_on_sentences",
        }
        self.assertTrue(expected.issubset(set(GRAMMAR_RULES.keys())))

    def test_all_rule_values_are_strings(self) -> None:
        for key, value in GRAMMAR_RULES.items():
            self.assertIsInstance(value, str, f"Rule '{key}' value is not a string")

    def test_article_usage_rule(self) -> None:
        rule = self.gh.get_grammar_rule("article_usage")
        self.assertIsNotNone(rule)
        self.assertIn("a", rule)
        self.assertIn("an", rule)

    def test_plural_rules_rule(self) -> None:
        rule = self.gh.get_grammar_rule("plural_rules")
        self.assertIsNotNone(rule)
        self.assertIn("plural", rule.lower())


class TestCommonMistakes(unittest.TestCase):
    """Tests for GrammarHelper.check_common_mistakes."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    def test_their_vs_there_misuse(self) -> None:
        # "their" before a form of 'be' suggests "there" or "they're"
        warnings = self.gh.check_common_mistakes("Their going to the store.")
        self.assertTrue(len(warnings) > 0)

    def test_your_vs_youre_misuse(self) -> None:
        warnings = self.gh.check_common_mistakes("Your welcome to join us.")
        self.assertTrue(len(warnings) > 0)

    def test_its_vs_its_contraction_misuse(self) -> None:
        # "its a nice day" — "its" used where "it's" is needed
        warnings = self.gh.check_common_mistakes("its a very good day")
        self.assertTrue(len(warnings) > 0)

    def test_more_then_vs_than(self) -> None:
        warnings = self.gh.check_common_mistakes("She is more beautiful then her sister.")
        self.assertTrue(len(warnings) > 0)

    def test_affect_as_noun_misuse(self) -> None:
        # "the affect" — "affect" used as a noun
        warnings = self.gh.check_common_mistakes("The affect of the drug was immediate.")
        self.assertTrue(len(warnings) > 0)

    def test_will_effect_vs_affect(self) -> None:
        warnings = self.gh.check_common_mistakes("The medicine will effect your health.")
        self.assertTrue(len(warnings) > 0)

    def test_no_warnings_for_correct_text(self) -> None:
        warnings = self.gh.check_common_mistakes("The cat sat on the mat.")
        self.assertEqual(warnings, [])

    def test_returns_list(self) -> None:
        result = self.gh.check_common_mistakes("Hello world")
        self.assertIsInstance(result, list)

    def test_loose_vs_lose(self) -> None:
        warnings = self.gh.check_common_mistakes("Don't loose your keys.")
        self.assertTrue(len(warnings) > 0)

    def test_weather_vs_whether(self) -> None:
        warnings = self.gh.check_common_mistakes("I don't know weather I should go.")
        self.assertTrue(len(warnings) > 0)

    def test_accept_vs_except_misuse(self) -> None:
        warnings = self.gh.check_common_mistakes("Please except my apology.")
        self.assertTrue(len(warnings) > 0)


class TestPluralization(unittest.TestCase):
    """Tests for GrammarHelper.pluralize."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    # --- Regular rules ---
    def test_default_add_s(self) -> None:
        self.assertEqual(self.gh.pluralize("book"), "books")
        self.assertEqual(self.gh.pluralize("car"), "cars")
        self.assertEqual(self.gh.pluralize("tree"), "trees")

    def test_es_for_s_ending(self) -> None:
        self.assertEqual(self.gh.pluralize("bus"), "buses")
        self.assertEqual(self.gh.pluralize("class"), "classes")

    def test_es_for_sh_ending(self) -> None:
        self.assertEqual(self.gh.pluralize("wish"), "wishes")
        self.assertEqual(self.gh.pluralize("brush"), "brushes")

    def test_es_for_ch_ending(self) -> None:
        self.assertEqual(self.gh.pluralize("church"), "churches")
        self.assertEqual(self.gh.pluralize("bench"), "benches")

    def test_es_for_x_ending(self) -> None:
        self.assertEqual(self.gh.pluralize("box"), "boxes")
        self.assertEqual(self.gh.pluralize("fox"), "foxes")

    def test_es_for_z_ending(self) -> None:
        self.assertEqual(self.gh.pluralize("buzz"), "buzzes")

    def test_consonant_y_to_ies(self) -> None:
        self.assertEqual(self.gh.pluralize("city"), "cities")
        self.assertEqual(self.gh.pluralize("party"), "parties")
        self.assertEqual(self.gh.pluralize("baby"), "babies")

    def test_vowel_y_adds_s(self) -> None:
        # vowel + y → just add s
        self.assertEqual(self.gh.pluralize("day"), "days")
        self.assertEqual(self.gh.pluralize("key"), "keys")

    def test_fe_to_ves(self) -> None:
        self.assertEqual(self.gh.pluralize("knife"), "knives")
        self.assertEqual(self.gh.pluralize("wife"), "wives")

    def test_consonant_o_adds_es(self) -> None:
        self.assertEqual(self.gh.pluralize("tomato"), "tomatoes")
        self.assertEqual(self.gh.pluralize("potato"), "potatoes")

    def test_consonant_o_exception_adds_s(self) -> None:
        self.assertEqual(self.gh.pluralize("photo"), "photos")
        self.assertEqual(self.gh.pluralize("piano"), "pianos")
        self.assertEqual(self.gh.pluralize("radio"), "radios")

    # --- Irregular plurals ---
    def test_irregular_man(self) -> None:
        self.assertEqual(self.gh.pluralize("man"), "men")

    def test_irregular_woman(self) -> None:
        self.assertEqual(self.gh.pluralize("woman"), "women")

    def test_irregular_child(self) -> None:
        self.assertEqual(self.gh.pluralize("child"), "children")

    def test_irregular_tooth(self) -> None:
        self.assertEqual(self.gh.pluralize("tooth"), "teeth")

    def test_irregular_foot(self) -> None:
        self.assertEqual(self.gh.pluralize("foot"), "feet")

    def test_irregular_goose(self) -> None:
        self.assertEqual(self.gh.pluralize("goose"), "geese")

    def test_irregular_mouse(self) -> None:
        self.assertEqual(self.gh.pluralize("mouse"), "mice")

    def test_irregular_ox(self) -> None:
        self.assertEqual(self.gh.pluralize("ox"), "oxen")

    def test_irregular_person(self) -> None:
        self.assertEqual(self.gh.pluralize("person"), "people")

    def test_irregular_fish(self) -> None:
        self.assertEqual(self.gh.pluralize("fish"), "fish")

    def test_irregular_sheep(self) -> None:
        self.assertEqual(self.gh.pluralize("sheep"), "sheep")

    def test_irregular_deer(self) -> None:
        self.assertEqual(self.gh.pluralize("deer"), "deer")

    def test_irregular_criterion(self) -> None:
        self.assertEqual(self.gh.pluralize("criterion"), "criteria")

    def test_irregular_phenomenon(self) -> None:
        self.assertEqual(self.gh.pluralize("phenomenon"), "phenomena")

    def test_irregular_datum(self) -> None:
        self.assertEqual(self.gh.pluralize("datum"), "data")

    def test_case_preservation_title(self) -> None:
        self.assertEqual(self.gh.pluralize("Man"), "Men")

    def test_case_preservation_upper(self) -> None:
        self.assertEqual(self.gh.pluralize("MAN"), "MEN")


class TestArticleSuggestion(unittest.TestCase):
    """Tests for GrammarHelper.suggest_article."""

    def setUp(self) -> None:
        self.gh = GrammarHelper()

    # --- "an" cases (vowel sounds) ---
    def test_an_before_apple(self) -> None:
        self.assertEqual(self.gh.suggest_article("apple"), "an")

    def test_an_before_elephant(self) -> None:
        self.assertEqual(self.gh.suggest_article("elephant"), "an")

    def test_an_before_hour(self) -> None:
        # silent 'h' → vowel sound
        self.assertEqual(self.gh.suggest_article("hour"), "an")

    def test_an_before_honest(self) -> None:
        self.assertEqual(self.gh.suggest_article("honest"), "an")

    def test_an_before_umbrella(self) -> None:
        self.assertEqual(self.gh.suggest_article("umbrella"), "an")

    def test_an_before_ice(self) -> None:
        self.assertEqual(self.gh.suggest_article("ice"), "an")

    def test_an_before_open(self) -> None:
        self.assertEqual(self.gh.suggest_article("open"), "an")

    # --- "a" cases (consonant sounds) ---
    def test_a_before_cat(self) -> None:
        self.assertEqual(self.gh.suggest_article("cat"), "a")

    def test_a_before_dog(self) -> None:
        self.assertEqual(self.gh.suggest_article("dog"), "a")

    def test_a_before_university(self) -> None:
        # starts with vowel letter but /j/ sound
        self.assertEqual(self.gh.suggest_article("university"), "a")

    def test_a_before_unique(self) -> None:
        self.assertEqual(self.gh.suggest_article("unique"), "a")

    def test_a_before_european(self) -> None:
        self.assertEqual(self.gh.suggest_article("european"), "a")

    def test_a_before_one(self) -> None:
        # "one" starts with /w/ sound
        self.assertEqual(self.gh.suggest_article("one"), "a")

    def test_empty_string_returns_a(self) -> None:
        self.assertEqual(self.gh.suggest_article(""), "a")

    def test_case_insensitive(self) -> None:
        self.assertEqual(self.gh.suggest_article("Apple"), "an")
        self.assertEqual(self.gh.suggest_article("UNIVERSITY"), "a")


if __name__ == "__main__":
    unittest.main()
