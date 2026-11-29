"""
XPhrase Generation - Léxico em Português (Brasil)

Os IDs de conceito são os mesmos de english_words.py e german_words.py.
Cada entrada já traz a informação gramatical necessária para concordância:
artigo (o/a, que define o gênero), formas de adjetivo (ms/fs/mp/fp) e a
posição do adjetivo ("pre" = antes do substantivo, "post" = depois).
As contrações (do/da, ao/à) são calculadas pelo motor gramatical.
"""

from ._util import collect_words

PORTUGUESE = {
    # [artigo, substantivo]
    "nouns": {
        "knowledge": ["o", "conhecimento"], "curiosity": ["a", "curiosidade"],
        "education": ["a", "educação"], "technology": ["a", "tecnologia"],
        "science": ["a", "ciência"], "music": ["a", "música"], "art": ["a", "arte"],
        "reading": ["a", "leitura"], "patience": ["a", "paciência"],
        "courage": ["a", "coragem"], "kindness": ["a", "gentileza"],
        "persistence": ["a", "persistência"], "discipline": ["a", "disciplina"],
        "honesty": ["a", "honestidade"], "gratitude": ["a", "gratidão"],
        "empathy": ["a", "empatia"], "respect": ["o", "respeito"], "love": ["o", "amor"],
        "hope": ["a", "esperança"], "creativity": ["a", "criatividade"],
        "imagination": ["a", "imaginação"], "friendship": ["a", "amizade"],
        "humility": ["a", "humildade"], "focus": ["o", "foco"], "effort": ["o", "esforço"],
        "dialogue": ["o", "diálogo"], "learning": ["o", "aprendizado"],
        "innovation": ["a", "inovação"], "mathematics": ["a", "matemática"],
        "nature": ["a", "natureza"], "silence": ["o", "silêncio"],
        "poetry": ["a", "poesia"], "cooperation": ["a", "cooperação"],
        "sport": ["o", "esporte"], "trust": ["a", "confiança"], "time": ["o", "tempo"],
        "ai": ["a", "inteligência artificial"], "internet": ["a", "internet"],
        "cryptography": ["a", "criptografia"],
        "digital_security": ["a", "segurança digital"],
        "mfa": ["a", "autenticação de dois fatores"], "vigilance": ["a", "vigilância"],
        # metas
        "wisdom": ["a", "sabedoria"], "success": ["o", "sucesso"],
        "happiness": ["a", "felicidade"], "freedom": ["a", "liberdade"],
        "peace": ["a", "paz"], "progress": ["o", "progresso"],
        "discovery": ["a", "descoberta"], "growth": ["o", "crescimento"],
        "excellence": ["a", "excelência"], "harmony": ["a", "harmonia"],
        "justice": ["a", "justiça"], "understanding": ["a", "compreensão"],
        "beauty": ["a", "beleza"],
    },
    # [3ª pessoa do singular, infinitivo]
    "verbs": {
        "open": ["abre", "abrir"], "reveal": ["revela", "revelar"],
        "create": ["cria", "criar"], "find": ["encontra", "encontrar"],
        "transform": ["transforma", "transformar"], "shape": ["molda", "moldar"],
        "improve": ["melhora", "melhorar"], "enrich": ["enriquece", "enriquecer"],
        "connect": ["conecta", "conectar"], "unite": ["une", "unir"],
        "nourish": ["alimenta", "alimentar"], "awaken": ["desperta", "despertar"],
        "inspire": ["inspira", "inspirar"], "protect": ["protege", "proteger"],
        "defend": ["defende", "defender"], "safeguard": ["resguarda", "resguardar"],
        "build": ["constrói", "construir"], "strengthen": ["fortalece", "fortalecer"],
    },
    "adjectives": {
        "new": {"ms": "novo", "fs": "nova", "mp": "novos", "fp": "novas", "pos": "pre"},
        "unexpected": {"ms": "inesperado", "fs": "inesperada", "mp": "inesperados",
                       "fp": "inesperadas", "pos": "post"},
        "countless": {"ms": "inúmero", "fs": "inúmera", "mp": "inúmeros",
                      "fp": "inúmeras", "pos": "pre"},
        "wonderful": {"ms": "maravilhoso", "fs": "maravilhosa", "mp": "maravilhosos",
                      "fp": "maravilhosas", "pos": "post"},
        "infinite": {"ms": "infinito", "fs": "infinita", "mp": "infinitos",
                     "fp": "infinitas", "pos": "post"},
        "better": {"ms": "melhor", "fs": "melhor", "mp": "melhores", "fp": "melhores",
                   "pos": "pre"},
        "different": {"ms": "diferente", "fs": "diferente", "mp": "diferentes",
                      "fp": "diferentes", "pos": "pre"},
        "distant": {"ms": "distante", "fs": "distante", "mp": "distantes",
                    "fp": "distantes", "pos": "post"},
        "many": {"ms": "muito", "fs": "muita", "mp": "muitos", "fp": "muitas",
                 "pos": "pre"},
        "solid": {"ms": "sólido", "fs": "sólida", "mp": "sólidos", "fp": "sólidas",
                  "pos": "post"},
        "lasting": {"ms": "duradouro", "fs": "duradoura", "mp": "duradouros",
                    "fp": "duradouras", "pos": "post"},
        "true": {"ms": "verdadeiro", "fs": "verdadeira", "mp": "verdadeiros",
                 "fp": "verdadeiras", "pos": "pre"},
        "great": {"ms": "grande", "fs": "grande", "mp": "grandes", "fp": "grandes",
                  "pos": "pre"},
        "important": {"ms": "importante", "fs": "importante", "mp": "importantes",
                      "fp": "importantes", "pos": "post"},
    },
    # "n" + "g": plural sem artigo que aceita adjetivo; "np": sintagma fixo.
    "objects": {
        "opportunities": {"n": "oportunidades", "g": "f"}, "doors": {"n": "portas", "g": "f"},
        "paths": {"n": "caminhos", "g": "m"}, "horizons": {"n": "horizontes", "g": "m"},
        "worlds": {"n": "mundos", "g": "m"}, "perspectives": {"n": "perspectivas", "g": "f"},
        "possibilities": {"n": "possibilidades", "g": "f"},
        "solutions": {"n": "soluções", "g": "f"}, "connections": {"n": "conexões", "g": "f"},
        "people": {"n": "pessoas", "g": "f"}, "hearts": {"n": "corações", "g": "m"},
        "cultures": {"n": "culturas", "g": "f"}, "generations": {"n": "gerações", "g": "f"},
        "communities": {"n": "comunidades", "g": "f"}, "nations": {"n": "nações", "g": "f"},
        "bridges": {"n": "pontes", "g": "f"},
        "relationships": {"n": "relacionamentos", "g": "m"},
        "friendships": {"n": "amizades", "g": "f"}, "teams": {"n": "equipes", "g": "f"},
        "the_world": {"np": "o mundo"}, "the_future": {"np": "o futuro"},
        "society": {"np": "a sociedade"}, "lives": {"np": "vidas"},
        "everyday_life": {"np": "o dia a dia"},
        "our_way_of_thinking": {"np": "nossa maneira de pensar"},
        "the_soul": {"np": "a alma"}, "the_mind": {"np": "a mente"},
        "the_heart": {"np": "o coração"}, "dreams": {"np": "sonhos"},
        "privacy": {"np": "a privacidade"}, "our_data": {"np": "nossos dados"},
        "digital_identities": {"np": "identidades digitais"},
        "communications": {"np": "as comunicações"}, "our_secrets": {"np": "nossos segredos"},
        "online_accounts": {"np": "contas on-line"},
    },
    "ends": {
        "every_day": "todos os dias", "step_by_step": "passo a passo",
        "little_by_little": "pouco a pouco", "without_borders": "sem fronteiras",
        "for_everyone": "para todos", "over_time": "com o tempo",
        "inevitable": "de maneira inevitável", "forever": "para sempre",
        "silently": "em silêncio", "deeply": "profundamente",
        "around_world": "pelo mundo inteiro", "beyond_words": "além das palavras",
        "every_moment": "a cada momento", "without_pause": "sem pausa",
    },
    # "Toda grande viagem começa com ..."
    "z": {
        "journey": {"n": "viagem", "g": "f"}, "discovery": {"n": "descoberta", "g": "f"},
        "change": {"n": "mudança", "g": "f"}, "idea": {"n": "ideia", "g": "f"},
        "project": {"n": "projeto", "g": "m"}, "dream": {"n": "sonho", "g": "m"},
        "revolution": {"n": "revolução", "g": "f"}, "victory": {"n": "vitória", "g": "f"},
    },
    "w": {
        "single_step": "um único passo", "question": "uma pergunta",
        "small_gesture": "um pequeno gesto", "bold_decision": "uma decisão ousada",
        "courage": "coragem", "curiosity": "curiosidade", "patience": "paciência",
    },
    "who": {
        "people": "as pessoas", "everyone": "todos", "students": "os estudantes",
        "families": "as famílias", "children": "as crianças", "companies": "as empresas",
        "users": "os usuários",
    },
    "acts": {
        "learn": "aprender", "communicate": "se comunicar", "work": "trabalhar",
        "share_ideas": "compartilhar ideias", "collaborate": "colaborar",
        "dream_bigger": "sonhar mais alto", "grow": "crescer",
        "understand_world": "compreender o mundo",
        "ask_better_questions": "fazer perguntas melhores",
        "share_secrets": "compartilhar segredos",
        "protect_accounts": "proteger suas contas", "store_data": "armazenar dados",
        "browse_internet": "navegar na internet",
    },
    "hows": {
        "anywhere": "em qualquer lugar", "any_time": "a qualquer momento",
        "without_borders": "sem fronteiras", "from_home": "de casa",
        "every_day": "todos os dias", "without_fear": "sem medo",
        "with_confidence": "com confiança", "safely": "com segurança",
    },
    "barriers": {
        "distance": ["a", "distância"], "language": ["o", "idioma"],
        "geography": ["a", "geografia"], "age": ["a", "idade"],
    },
}

# Mantido por compatibilidade com o XPhrase <= 1.0.4.
PORTUGUESE_WORDS = collect_words(PORTUGUESE)
