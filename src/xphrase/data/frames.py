"""
XPhrase Generation - semantic frames (language independent)

Each frame is a small sentence "blueprint". Every slot holds a list of
concept IDs that are resolved by the per-language lexicons
(english_words.py, portuguese_words.py, german_words.py).

Design rule: inside a frame, EVERY combination of slot values must produce a
meaningful sentence. That is why subjects, verbs and objects are grouped by
meaning (things that "open doors", things that "connect people", things that
"protect data"...). Because every combination is valid, the total number of
sentences is simply the sum, over frames, of the product of slot sizes - and
sampling one integer uniformly in [0, TOTAL) gives an exact, auditable entropy.

`None` inside a slot means "leave this slot empty" (e.g. no adjective).
"""

# Order in which the slots of each frame type are enumerated (mixed radix).
SLOT_ORDER = {
    "svo": ["subj", "tense", "verb", "adj", "obj", "end"],
    "maxim": ["form", "x", "y"],
    "begins": ["adj", "z", "w"],
    "thanks": ["x", "who", "act", "how"],
    "barrier": ["x", "y"],
}

TENSES = ["present", "future", "can"]

# Reusable pools -------------------------------------------------------------
_PL_ADJ_OPEN = [None, "new", "unexpected", "countless", "wonderful", "infinite", "better"]
_OPENERS = ["knowledge", "curiosity", "education", "technology", "science", "reading",
            "courage", "creativity", "imagination", "innovation", "learning", "mathematics",
            "persistence", "art", "music", "friendship", "hope", "ai", "internet", "dialogue",
            "time", "effort"]
_ENDS_OPEN = [None, "every_day", "step_by_step", "little_by_little", "without_borders",
              "for_everyone", "over_time", "inevitable"]

FRAMES = [
    # 1. Knowledge opens new doors -----------------------------------------
    {
        "id": "open_paths", "type": "svo",
        "slots": {
            "subj": _OPENERS,
            "tense": TENSES,
            "verb": ["open", "reveal"],
            "adj": _PL_ADJ_OPEN,
            "obj": ["opportunities", "paths", "horizons", "worlds", "perspectives",
                    "possibilities"],
            "end": _ENDS_OPEN,
        },
    },
    # 1b. Doors are opened, never "revealed" --------------------------------
    {
        "id": "open_doors", "type": "svo",
        "slots": {
            "subj": _OPENERS,
            "tense": TENSES,
            "verb": ["open"],
            "adj": _PL_ADJ_OPEN,
            "obj": ["doors"],
            "end": _ENDS_OPEN,
        },
    },
    # 2. Curiosity finds new solutions -------------------------------------
    {
        "id": "create_solutions", "type": "svo",
        "slots": {
            "subj": _OPENERS,
            "tense": TENSES,
            "verb": ["create", "find"],
            "adj": _PL_ADJ_OPEN,
            "obj": ["opportunities", "solutions", "paths", "connections"],
            "end": _ENDS_OPEN,
        },
    },
    # 3. AI will transform the world in an inevitable way ------------------
    {
        "id": "transform_world", "type": "svo",
        "slots": {
            "subj": ["knowledge", "education", "technology", "science", "music", "art", "love",
                     "kindness", "innovation", "ai", "internet", "creativity", "courage",
                     "reading", "mathematics", "cryptography", "time", "empathy", "curiosity"],
            "tense": TENSES,
            "verb": ["transform", "shape"],
            "adj": [None],
            "obj": ["the_world", "the_future", "society", "lives", "everyday_life",
                    "our_way_of_thinking"],
            "end": [None, "forever", "inevitable", "every_day", "silently", "step_by_step",
                    "little_by_little", "deeply"],
        },
    },
    # 4. Kindness improves lives every day ----------------------------------
    {
        "id": "improve_lives", "type": "svo",
        "slots": {
            "subj": ["music", "art", "kindness", "love", "education", "technology", "science",
                     "reading", "friendship", "empathy", "gratitude", "nature", "poetry",
                     "innovation", "ai"],
            "tense": TENSES,
            "verb": ["improve", "enrich"],
            "adj": [None],
            "obj": ["the_world", "society", "lives", "everyday_life", "communities"],
            "end": [None, "every_day", "silently", "little_by_little", "forever",
                    "step_by_step"],
        },
    },
    # 5. Music connects distant cultures without borders --------------------
    {
        "id": "connect_people", "type": "svo",
        "slots": {
            "subj": ["music", "art", "friendship", "internet", "technology", "love", "empathy",
                     "kindness", "dialogue", "respect", "poetry", "sport"],
            "tense": TENSES,
            "verb": ["connect", "unite"],
            "adj": [None, "different", "distant", "many"],
            "obj": ["people", "hearts", "cultures", "generations", "communities", "nations"],
            "end": [None, "without_borders", "around_world", "every_day", "beyond_words",
                    "over_time"],
        },
    },
    # 6. Reading nourishes the soul -----------------------------------------
    {
        "id": "nourish_soul", "type": "svo",
        "slots": {
            "subj": ["reading", "music", "art", "curiosity", "nature", "poetry",
                     "knowledge", "imagination", "hope", "friendship", "love", "gratitude"],
            "tense": TENSES,
            "verb": ["nourish", "awaken", "inspire"],
            "adj": [None],
            "obj": ["the_soul", "the_mind", "the_heart", "dreams"],
            "end": [None, "every_day", "silently", "little_by_little", "forever", "deeply"],
        },
    },
    # 7. Cryptography protects our data at every moment ---------------------
    {
        "id": "protect_data", "type": "svo",
        "slots": {
            "subj": ["cryptography", "digital_security", "mfa", "vigilance"],
            "tense": TENSES,
            "verb": ["protect", "defend", "safeguard"],
            "adj": [None],
            "obj": ["privacy", "our_data", "digital_identities", "communications",
                    "our_secrets", "online_accounts"],
            "end": [None, "every_day", "silently", "every_moment", "without_pause",
                    "around_world"],
        },
    },
    # 8. Patience builds solid bridges --------------------------------------
    {
        "id": "build_bridges", "type": "svo",
        "slots": {
            "subj": ["patience", "courage", "trust", "kindness", "dialogue", "empathy",
                     "respect", "cooperation", "honesty", "humility", "gratitude"],
            "tense": TENSES,
            "verb": ["build", "strengthen"],
            "adj": [None, "solid", "lasting", "true", "new"],
            "obj": ["bridges", "relationships", "friendships", "communities", "teams"],
            "end": [None, "every_day", "step_by_step", "little_by_little", "over_time"],
        },
    },
    # 9. Maxims: personal virtues -> achievement ----------------------------
    {
        "id": "maxim_personal", "type": "maxim",
        "slots": {
            "form": ["key", "without", "where"],
            "x": ["patience", "persistence", "discipline", "focus", "effort", "courage",
                  "curiosity"],
            "y": ["wisdom", "success", "progress", "growth", "excellence", "discovery"],
        },
    },
    # 10. Maxims: relational virtues -> harmony -----------------------------
    {
        "id": "maxim_relational", "type": "maxim",
        "slots": {
            "form": ["key", "without", "where"],
            "x": ["kindness", "honesty", "gratitude", "empathy", "respect", "love", "hope",
                  "humility", "dialogue"],
            "y": ["happiness", "peace", "harmony", "trust", "friendship", "justice",
                  "understanding"],
        },
    },
    # 11. Maxims: knowledge -> freedom --------------------------------------
    {
        "id": "maxim_knowledge", "type": "maxim",
        "slots": {
            "form": ["key", "without", "where"],
            "x": ["knowledge", "education", "reading", "learning", "science", "creativity",
                  "imagination", "innovation"],
            "y": ["wisdom", "progress", "discovery", "growth", "freedom", "understanding",
                  "success"],
        },
    },
    # 12. Maxims: art & nature -> beauty ------------------------------------
    {
        "id": "maxim_beauty", "type": "maxim",
        "slots": {
            "form": ["key", "without", "where"],
            "x": ["music", "art", "poetry", "nature", "silence"],
            "y": ["happiness", "harmony", "peace", "beauty"],
        },
    },
    # 13. Every great journey begins with a single step ---------------------
    {
        "id": "begins_with", "type": "begins",
        "slots": {
            "adj": [None, "great", "new", "important"],
            "z": ["journey", "discovery", "change", "idea", "project", "dream", "revolution",
                  "victory"],
            "w": ["single_step", "question", "small_gesture", "bold_decision", "courage",
                  "curiosity", "patience"],
        },
    },
    # 14. Thanks to the internet, people can learn anywhere -----------------
    {
        "id": "thanks_connected", "type": "thanks",
        "slots": {
            "x": ["internet", "technology", "ai"],
            "who": ["people", "everyone", "students", "families"],
            "act": ["learn", "communicate", "work", "share_ideas", "collaborate"],
            "how": ["anywhere", "any_time", "without_borders", "from_home"],
        },
    },
    # 15. Thanks to reading, children can dream bigger ----------------------
    {
        "id": "thanks_growth", "type": "thanks",
        "slots": {
            "x": ["education", "reading", "science", "knowledge", "curiosity"],
            "who": ["people", "everyone", "students", "children"],
            "act": ["dream_bigger", "grow", "understand_world", "ask_better_questions"],
            "how": [None, "every_day", "without_fear", "with_confidence"],
        },
    },
    # 16. Thanks to 2FA, users can protect their accounts without fear -------
    {
        "id": "thanks_security", "type": "thanks",
        "slots": {
            "x": ["cryptography", "digital_security", "mfa", "vigilance"],
            "who": ["people", "everyone", "companies", "users"],
            "act": ["communicate", "share_secrets", "protect_accounts", "store_data",
                    "browse_internet"],
            "how": [None, "safely", "without_fear", "with_confidence"],
        },
    },
    # 17. Thanks to the internet, distance is no longer a barrier ------------
    {
        "id": "no_barrier", "type": "barrier",
        "slots": {
            "x": ["internet", "technology", "ai"],
            "y": ["distance", "language", "geography", "age"],
        },
    },
]
