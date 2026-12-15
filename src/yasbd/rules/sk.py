import re

from yasbd.rules.base import Rules


# fmt: off
class SkRules(Rules):


    TITLE_ABBRVS = Rules.TITLE_ABBRVS | {
        "p", "pani", "sl", "doc",
    }

    DOTTED_GEOPOL_ABBRVS = Rules.DOTTED_GEOPOL_ABBRVS | {
        "S.R", "E.Ú", "O.S.N",
    }

    CORP_ENTITY_ABBRVS = Rules.CORP_ENTITY_ABBRVS | {
        "sp", "spol",
    }

    REFERENCE_ABBRVS = Rules.REFERENCE_ABBRVS | {
        "s", "č", "zv", "vyd", "roč", "čís", "ods", "písm",
        "par", "obr", "obv", "odd", "pok", "pozn",
        "str", "st", "kol", "zn", "hod", "atď",
    }

    SECTION_MARKERS = Rules.SECTION_MARKERS | {
        "Kapitola", "Časť", "Oddiel", "Príloha",
        "Hlava", "Diel", "Odsek",
    }

    INLINE_ONLY_ABBRVS = Rules.INLINE_ONLY_ABBRVS | {
        "napr", "tzv", "t.j", "príp", "resp", "tzn",
        "viď", "cca",
    }

    DATE_ABBRVS = Rules.DATE_ABBRVS | {
        "ne", "po", "ut", "st", "št", "pi", "so",
    }

    COMMON_SENT_STARTERS = {
        # Pronouns
        "Ja", "Ty", "On", "Ona", "Ono",
        "My", "Vy", "Oni", "Ten", "Tá", "To",
        "Tento", "Táto", "Toto", "Tí", "Tie",

        # Adverbs
        "Potom", "Následne", "Medzitým",
        "Najprv", "Nakoniec", "Napokon",
        "Vtedy", "Zrazu", "Znovu", "Dnes",
        "Včera", "Zajtra", "Teraz", "Už", "Ešte",
        "Neskôr",

        # Discourse / transition starters (sentence-level only)
        "Avšak", "Preto", "Teda", "Čiže",
        "Z toho vyplýva", "To znamená",

        # Coordinating sentence starters
        # (only true sentence-initial usage)
        "A", "Ale", "No", "Tak",

        # Question words
        "Kto", "Čo", "Kedy", "Kde", "Prečo", "Ako",
        "Koľko", "Ktorý", "Ktorá", "Ktoré", "Kým", "Či"
    }

    # fmt: on
    @classmethod
    def _compile_regex_dynamically(cls):
        """Override base regex compilation to handle dotted dates."""
        super()._compile_regex_dynamically()

        cls.MID_SENTENCE_FINDER_LST.append(
            re.compile(rf"""
                \d{{2}}\.\s+\d{{4}}\.
                (?!\s+{cls.COMMON_STARTERS_PATTERN})
                """, re.X
            )
        )
