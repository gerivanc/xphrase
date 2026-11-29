"""
XPhrase Generation - English lexicon

Concept IDs are shared with portuguese_words.py and german_words.py, so the
same sentence can be realized in all three languages (see frames.py).
"""

from ._util import collect_words

ENGLISH = {
    # Abstract nouns used as subjects, in maxims and after "Thanks to".
    "nouns": {
        "knowledge": "knowledge", "curiosity": "curiosity", "education": "education",
        "technology": "technology", "science": "science", "music": "music", "art": "art",
        "reading": "reading", "patience": "patience", "courage": "courage",
        "kindness": "kindness", "persistence": "persistence", "discipline": "discipline",
        "honesty": "honesty", "gratitude": "gratitude", "empathy": "empathy",
        "respect": "respect", "love": "love", "hope": "hope", "creativity": "creativity",
        "imagination": "imagination", "friendship": "friendship", "humility": "humility",
        "focus": "focus", "effort": "effort", "dialogue": "dialogue", "learning": "learning",
        "innovation": "innovation", "mathematics": "mathematics", "nature": "nature",
        "silence": "silence", "poetry": "poetry", "cooperation": "cooperation",
        "sport": "sport", "trust": "trust", "time": "time",
        "ai": "artificial intelligence", "internet": "the internet",
        "cryptography": "cryptography", "digital_security": "digital security",
        "mfa": "two-factor authentication", "vigilance": "vigilance",
        # goals
        "wisdom": "wisdom", "success": "success", "happiness": "happiness",
        "freedom": "freedom", "peace": "peace", "progress": "progress",
        "discovery": "discovery", "growth": "growth", "excellence": "excellence",
        "harmony": "harmony", "justice": "justice", "understanding": "understanding",
        "beauty": "beauty",
    },
    # [3rd person singular, infinitive]
    "verbs": {
        "open": ["opens", "open"], "reveal": ["reveals", "reveal"],
        "create": ["creates", "create"], "find": ["finds", "find"],
        "transform": ["transforms", "transform"], "shape": ["shapes", "shape"],
        "improve": ["improves", "improve"], "enrich": ["enriches", "enrich"],
        "connect": ["connects", "connect"], "unite": ["unites", "unite"],
        "nourish": ["nourishes", "nourish"], "awaken": ["awakens", "awaken"],
        "inspire": ["inspires", "inspire"], "protect": ["protects", "protect"],
        "defend": ["defends", "defend"], "safeguard": ["safeguards", "safeguard"],
        "build": ["builds", "build"], "strengthen": ["strengthens", "strengthen"],
    },
    "adjectives": {
        "new": "new", "unexpected": "unexpected", "countless": "countless",
        "wonderful": "wonderful", "infinite": "infinite", "better": "better",
        "different": "different", "distant": "distant", "many": "many",
        "solid": "solid", "lasting": "lasting", "true": "true",
        "great": "great", "important": "important",
    },
    # "n": bare plural that accepts an adjective; "np": fixed noun phrase.
    "objects": {
        "opportunities": {"n": "opportunities"}, "doors": {"n": "doors"},
        "paths": {"n": "paths"}, "horizons": {"n": "horizons"}, "worlds": {"n": "worlds"},
        "perspectives": {"n": "perspectives"}, "possibilities": {"n": "possibilities"},
        "solutions": {"n": "solutions"}, "connections": {"n": "connections"},
        "people": {"n": "people"}, "hearts": {"n": "hearts"}, "cultures": {"n": "cultures"},
        "generations": {"n": "generations"}, "communities": {"n": "communities"},
        "nations": {"n": "nations"}, "bridges": {"n": "bridges"},
        "relationships": {"n": "relationships"}, "friendships": {"n": "friendships"},
        "teams": {"n": "teams"},
        "the_world": {"np": "the world"}, "the_future": {"np": "the future"},
        "society": {"np": "society"}, "lives": {"np": "lives"},
        "everyday_life": {"np": "everyday life"},
        "our_way_of_thinking": {"np": "our way of thinking"},
        "the_soul": {"np": "the soul"}, "the_mind": {"np": "the mind"},
        "the_heart": {"np": "the heart"}, "dreams": {"np": "dreams"},
        "privacy": {"np": "privacy"}, "our_data": {"np": "our data"},
        "digital_identities": {"np": "digital identities"},
        "communications": {"np": "communications"}, "our_secrets": {"np": "our secrets"},
        "online_accounts": {"np": "online accounts"},
    },
    "ends": {
        "every_day": "every day", "step_by_step": "step by step",
        "little_by_little": "little by little", "without_borders": "without borders",
        "for_everyone": "for everyone", "over_time": "over time",
        "inevitable": "in an inevitable way", "forever": "forever",
        "silently": "silently", "deeply": "deeply", "around_world": "around the world",
        "beyond_words": "beyond words", "every_moment": "at every moment",
        "without_pause": "without pause",
    },
    # "Every great journey begins with ..."
    "z": {
        "journey": "journey", "discovery": "discovery", "change": "change", "idea": "idea",
        "project": "project", "dream": "dream", "revolution": "revolution",
        "victory": "victory",
    },
    "w": {
        "single_step": "a single step", "question": "a question",
        "small_gesture": "a small gesture", "bold_decision": "a bold decision",
        "courage": "courage", "curiosity": "curiosity", "patience": "patience",
    },
    "who": {
        "people": "people", "everyone": "everyone", "students": "students",
        "families": "families", "children": "children", "companies": "companies",
        "users": "users",
    },
    "acts": {
        "learn": "learn", "communicate": "communicate", "work": "work",
        "share_ideas": "share ideas", "collaborate": "collaborate",
        "dream_bigger": "dream bigger", "grow": "grow",
        "understand_world": "understand the world",
        "ask_better_questions": "ask better questions", "share_secrets": "share secrets",
        "protect_accounts": "protect their accounts", "store_data": "store data",
        "browse_internet": "browse the internet",
    },
    "hows": {
        "anywhere": "anywhere", "any_time": "at any time",
        "without_borders": "without borders", "from_home": "from home",
        "every_day": "every day", "without_fear": "without fear",
        "with_confidence": "with confidence", "safely": "safely",
    },
    "barriers": {
        "distance": "distance", "language": "language", "geography": "geography",
        "age": "age",
    },
}


# Kept for backward compatibility with XPhrase <= 1.0.4.
ENGLISH_WORDS = collect_words(ENGLISH)
