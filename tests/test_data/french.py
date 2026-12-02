ISO_CODE = "fr"
TEST_DATA = [
    # Basic punctuation
    "Bonjour tout le monde.| Comment allez-vous?| Je vais bien.",
    "Quel est votre nom?| Mon nom est Pierre.",
    "Le voilà!| Je l'ai trouvé.",

    # Abbreviations
    "M. Dupont est un professeur.",
    "Veuillez consulter la p. 55 du livre.",
    "Voir fig. 3 dans le chap. 5.",
    "L'ouvrage est publié dans le t. II du recueil.",
    "Le rapport a été publié en janv. 2024.",
    "Elle est arrivée un lun. matin.",
    "Rendez-vous au 12 av. des Champs-Élysées.",
    "Ils habitent au 5 bd. Saint-Michel.",
    "L'ambassadeur a rencontré LL. AA. le prince et la princesse.",

    # structural headings
    "Chapitre 1. Introduction.| Il faisait sombre. | Rien ne bougeait.",
    "Partie II. Analyse.| Le système commence ici. | L’initialisation suit.",
    "Les données ont été validées.| Chapitre 4. Méthodologie.",

    # Parentheses and quotes
    "Il a dit (Je viendrai demain.) pendant la réunion.",
    "Il a demandé: Êtes-vous prêt?| J'ai répondu oui.",
    "Léa dit : « Bonjour ! Je suis Léa. Et toi ? »",
    'Elle s\'est tournée vers lui, "C\'est magnifique." dit-elle.',

    # Closing quote + em-dash: lowercase stays attached, uppercase splits (fix for #437)
    "« C'est une vraie découverte ! » — ont dit des collègues de l'académie.",
    "« C'est une vraie découverte ! »| — Ensuite, la discussion a commencé.",

    # Ellipsis
    "Le projet était presque terminé... mais nous avons trouvé un problème.",
    'Il a dit: "Comment avons-nous pu manquer cela!..."| Puis il s\'en va.',

    # Numerals after abbreviations (fix for #432)
    "Il attend dep. 14 h.| Le train arrive.",
    "Environ env. 50000 hab. ici.| Très dynamique.",
    "Appelez au tél. 01 42 68 55 00.| C'est ouvert.",
    "Bât. 4, esc. 2, ét. 3, appt. 12.| Sonnez ici.",
    "Art. 12, al. 2 du code.| C'est clair.",
    "Voir par. 5 du contrat.| Signez ici.",
    "Vol. 4, liv. 1 de l'ouvrage.| Tout y est.",
    "Indiquez la réf. 9842 ici.| Merci.",
    "Carte à l'éch. 1/50000.| Elle est précise.",
    "Conserver à temp. 20 °C.| Ne pas congeler.",

    # est (fix for #164)
    "Il est...| Ensuite il est parti.",
    "Il est.| Il Etait.| Il sera.",
]
