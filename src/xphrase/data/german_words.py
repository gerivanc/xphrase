"""
XPhrase Generation - Deutsches Lexikon

Die Konzept-IDs sind dieselben wie in english_words.py und portuguese_words.py.
Substantive: [Artikel, Nominativ, Genitiv-Form (optional)].
Der Artikel bestimmt das Genus (der = m, die = f, das = n). Die Genitiv-Form
wird nur für "Dank ..." gebraucht (z. B. "Dank des Internets").
Objekte: "def" = bestimmtes Objekt (steht vor der Adverbialangabe),
sonst unbestimmt (steht danach) - natürliche deutsche Wortstellung.
"""

from ._util import collect_words

GERMAN = {
    "nouns": {
        "knowledge": ["das", "Wissen", "Wissens"], "curiosity": ["die", "Neugier"],
        "education": ["die", "Bildung"], "technology": ["die", "Technologie"],
        "science": ["die", "Wissenschaft"], "music": ["die", "Musik"],
        "art": ["die", "Kunst"], "reading": ["das", "Lesen", "Lesens"],
        "patience": ["die", "Geduld"], "courage": ["der", "Mut", "Mutes"],
        "kindness": ["die", "Freundlichkeit"], "persistence": ["die", "Beharrlichkeit"],
        "discipline": ["die", "Disziplin"], "honesty": ["die", "Ehrlichkeit"],
        "gratitude": ["die", "Dankbarkeit"], "empathy": ["die", "Empathie"],
        "respect": ["der", "Respekt", "Respekts"], "love": ["die", "Liebe"],
        "hope": ["die", "Hoffnung"], "creativity": ["die", "Kreativität"],
        "imagination": ["die", "Fantasie"], "friendship": ["die", "Freundschaft"],
        "humility": ["die", "Demut"], "focus": ["der", "Fokus", "Fokus"],
        "effort": ["der", "Fleiß", "Fleißes"], "dialogue": ["der", "Dialog", "Dialogs"],
        "learning": ["das", "Lernen", "Lernens"], "innovation": ["die", "Innovation"],
        "mathematics": ["die", "Mathematik"], "nature": ["die", "Natur"],
        "silence": ["die", "Stille"], "poetry": ["die", "Poesie"],
        "cooperation": ["die", "Zusammenarbeit"], "sport": ["der", "Sport", "Sports"],
        "trust": ["das", "Vertrauen", "Vertrauens"], "time": ["die", "Zeit"],
        "ai": ["die", "künstliche Intelligenz", "künstlichen Intelligenz"],
        "internet": ["das", "Internet", "Internets"],
        "cryptography": ["die", "Kryptografie"],
        "digital_security": ["die", "digitale Sicherheit", "digitalen Sicherheit"],
        "mfa": ["die", "Zwei-Faktor-Authentifizierung"],
        "vigilance": ["die", "Wachsamkeit"],
        # Ziele
        "wisdom": ["die", "Weisheit"], "success": ["der", "Erfolg", "Erfolgs"],
        "happiness": ["das", "Glück", "Glücks"], "freedom": ["die", "Freiheit"],
        "peace": ["der", "Frieden", "Friedens"],
        "progress": ["der", "Fortschritt", "Fortschritts"],
        "discovery": ["die", "Entdeckung"], "growth": ["das", "Wachstum", "Wachstums"],
        "excellence": ["die", "Exzellenz"], "harmony": ["die", "Harmonie"],
        "justice": ["die", "Gerechtigkeit"],
        "understanding": ["das", "Verständnis", "Verständnisses"],
        "beauty": ["die", "Schönheit"],
    },
    # [3. Person Singular, Infinitiv, (abtrennbares Präfix)]
    "verbs": {
        "open": ["öffnet", "öffnen"], "reveal": ["zeigt", "zeigen"],
        "create": ["schafft", "schaffen"], "find": ["findet", "finden"],
        "transform": ["verändert", "verändern"], "shape": ["prägt", "prägen"],
        "improve": ["verbessert", "verbessern"], "enrich": ["bereichert", "bereichern"],
        "connect": ["verbindet", "verbinden"], "unite": ["vereint", "vereinen"],
        "nourish": ["nährt", "nähren"], "awaken": ["weckt", "wecken"],
        "inspire": ["inspiriert", "inspirieren"], "protect": ["schützt", "schützen"],
        "defend": ["verteidigt", "verteidigen"], "safeguard": ["sichert", "sichern"],
        "build": ["baut", "aufbauen", "auf"], "strengthen": ["stärkt", "stärken"],
    },
    # Plural ohne Artikel (starke Flexion) bzw. nach "jede/jeder/jedes" (schwach):
    # beide Formen enden hier auf -e.
    "adjectives": {
        "new": "neue", "unexpected": "unerwartete", "countless": "unzählige",
        "wonderful": "wunderbare", "infinite": "unendliche", "better": "bessere",
        "different": "verschiedene", "distant": "ferne", "many": "viele",
        "solid": "solide", "lasting": "dauerhafte", "true": "echte",
        "great": "große", "important": "wichtige",
    },
    "objects": {
        "opportunities": {"n": "Chancen"}, "doors": {"n": "Türen"}, "paths": {"n": "Wege"},
        "horizons": {"n": "Horizonte"}, "worlds": {"n": "Welten"},
        "perspectives": {"n": "Perspektiven"}, "possibilities": {"n": "Möglichkeiten"},
        "solutions": {"n": "Lösungen"}, "connections": {"n": "Verbindungen"},
        "people": {"n": "Menschen"}, "hearts": {"n": "Herzen"}, "cultures": {"n": "Kulturen"},
        "generations": {"n": "Generationen"}, "communities": {"n": "Gemeinschaften"},
        "nations": {"n": "Nationen"}, "bridges": {"n": "Brücken"},
        "relationships": {"n": "Beziehungen"}, "friendships": {"n": "Freundschaften"},
        "teams": {"n": "Teams"},
        "the_world": {"np": "die Welt", "def": True},
        "the_future": {"np": "die Zukunft", "def": True},
        "society": {"np": "die Gesellschaft", "def": True},
        "lives": {"np": "Leben", "def": True},
        "everyday_life": {"np": "unseren Alltag", "def": True},
        "our_way_of_thinking": {"np": "unsere Denkweise", "def": True},
        "the_soul": {"np": "die Seele", "def": True},
        "the_mind": {"np": "den Geist", "def": True},
        "the_heart": {"np": "das Herz", "def": True},
        "dreams": {"np": "Träume"},
        "privacy": {"np": "die Privatsphäre", "def": True},
        "our_data": {"np": "unsere Daten", "def": True},
        "digital_identities": {"np": "digitale Identitäten"},
        "communications": {"np": "die Kommunikation", "def": True},
        "our_secrets": {"np": "unsere Geheimnisse", "def": True},
        "online_accounts": {"np": "Online-Konten"},
    },
    "ends": {
        "every_day": "jeden Tag", "step_by_step": "Schritt für Schritt",
        "little_by_little": "nach und nach", "without_borders": "ohne Grenzen",
        "for_everyone": "für alle", "over_time": "mit der Zeit",
        "inevitable": "auf unvermeidliche Weise", "forever": "für immer",
        "silently": "im Stillen", "deeply": "zutiefst",
        "around_world": "auf der ganzen Welt", "beyond_words": "jenseits der Worte",
        "every_moment": "in jedem Moment", "without_pause": "ohne Pause",
    },
    # "Jede große Reise beginnt mit ..."
    "z": {
        "journey": {"n": "Reise", "g": "f"}, "discovery": {"n": "Entdeckung", "g": "f"},
        "change": {"n": "Veränderung", "g": "f"}, "idea": {"n": "Idee", "g": "f"},
        "project": {"n": "Projekt", "g": "n"}, "dream": {"n": "Traum", "g": "m"},
        "revolution": {"n": "Revolution", "g": "f"}, "victory": {"n": "Sieg", "g": "m"},
    },
    # Dativ nach "mit"
    "w": {
        "single_step": "einem einzigen Schritt", "question": "einer Frage",
        "small_gesture": "einer kleinen Geste", "bold_decision": "einer mutigen Entscheidung",
        "courage": "Mut", "curiosity": "Neugier", "patience": "Geduld",
    },
    "who": {
        "people": "Menschen", "everyone": "alle", "students": "Studierende",
        "families": "Familien", "children": "Kinder", "companies": "Unternehmen",
        "users": "Nutzer",
    },
    # Infinitivgruppen (Verb am Ende)
    "acts": {
        "learn": "lernen", "communicate": "kommunizieren", "work": "arbeiten",
        "share_ideas": "Ideen teilen", "collaborate": "zusammenarbeiten",
        "dream_bigger": "größer träumen", "grow": "wachsen",
        "understand_world": "die Welt verstehen",
        "ask_better_questions": "bessere Fragen stellen",
        "share_secrets": "Geheimnisse teilen",
        "protect_accounts": "ihre Konten schützen", "store_data": "Daten speichern",
        "browse_internet": "im Internet surfen",
    },
    "hows": {
        "anywhere": "überall", "any_time": "jederzeit", "without_borders": "ohne Grenzen",
        "from_home": "von zu Hause aus", "every_day": "jeden Tag",
        "without_fear": "ohne Angst", "with_confidence": "mit Zuversicht",
        "safely": "sicher",
    },
    "barriers": {
        "distance": ["die", "Entfernung"], "language": ["die", "Sprache"],
        "geography": ["die", "Geografie"], "age": ["das", "Alter"],
    },
}

# Für Abwärtskompatibilität mit XPhrase <= 1.0.4.
GERMAN_WORDS = collect_words(GERMAN)
