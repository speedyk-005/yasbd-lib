# Adapted from The Golden Rules Set, a sentence segmentation test suite
# developed by the TM-Town dev team and used by Pragmatic Segmenter.
# This version was inherited via pySBD and further modified.
#
# Some cases were removed or altered because the original expectations
# did not match realistic modern usage:
#
#   - `⁃9. The first item ⁃10. The second item`: In professional
#     typography, an item is bulleted or numbered, rarely both. Seeing `⁃9.`
#     reads like the author couldn't decide which style to use.
#   - Ellipsis split mid-thought: test expected a sentence break at the
#     ellipsis. In reality, "compounds . . . . The practice" keeps the ellipsis
#     attached to the first clause.
#   - "At 5 a.m. Mr. Smith went to the bank...": test expected a split at
#     "5 a.m." but the real issue is a missing comma. When you put time at the
#     beginning of a sentence in writing, it's usually followed by a comma.
#     The input was fixed.
#   - Single-quote dialog ("'This is great.' she said."): the original input had
#     a period inside the quote, but dialogue tags require a comma. Corrected to
#     "'This is great,' she said." to match real writing.
#
# Also added cases for abbreviation chains, mixed CJK, contiguous terminators,
# OCR noise, and other edge cases the original data didn't cover.

GOLDEN_EN_RULES_TEST_CASES = [
    ("Hello World. My name is Jonas.", ["Hello World.", "My name is Jonas."]),
    (
        "What is your name? My name is Jonas.",
        ["What is your name?", "My name is Jonas."],
    ),
    ("There it is! I found it.", ["There it is!", "I found it."]),
    ("My name is Jonas E. Smith.", ["My name is Jonas E. Smith."]),
    ("Please turn to p. 55.", ["Please turn to p. 55."]),
    ("Were Jane and co. at the party?", ["Were Jane and co. at the party?"]),
    (
        "They closed the deal with Pitt, Briggs & Co. at noon.",
        ["They closed the deal with Pitt, Briggs & Co. at noon."],
    ),
    (
        "Let's ask Jane and co. They should know.",
        ["Let's ask Jane and co.", "They should know."],
    ),
    (
        "They closed the deal with Pitt, Briggs & Co. It closed yesterday.",
        ["They closed the deal with Pitt, Briggs & Co.", "It closed yesterday."],
    ),
    ("I can see Mt. Fuji from here.", ["I can see Mt. Fuji from here."]),
    (
        "St. Michael's Church is on 5th st. near the light.",
        ["St. Michael's Church is on 5th st. near the light."],
    ),
    ("That is JFK Jr.'s book.", ["That is JFK Jr.'s book."]),
    ("I visited the U.S.A. last year.", ["I visited the U.S.A. last year."]),
    (
        "I live in the E.U. How about you?",
        ["I live in the E.U.", "How about you?"],
    ),
    (
        "I live in the U.S. How about you?",
        ["I live in the U.S.", "How about you?"],
    ),
    (
        "He serves in the U.S. Army.",
        ["He serves in the U.S. Army."],
    ),
    (
        "The U.S. government passed a new law.",
        ["The U.S. government passed a new law."],
    ),
    (
        "I have lived in the U.S. for 20 years.",
        ["I have lived in the U.S. for 20 years."],
    ),
    (
        "At 5 a.m., Mr. Smith went to the bank. He left the bank at 6 P.M. Mr. Smith then went to the store.",
        [
            "At 5 a.m., Mr. Smith went to the bank.",
            "He left the bank at 6 P.M.",
            "Mr. Smith then went to the store.",
        ],
    ),
    ("She has $100.00 in her bag.", ["She has $100.00 in her bag."]),
    ("She has $100.00. It is in her bag.", ["She has $100.00.", "It is in her bag."]),
    (
        "He teaches science (He previously worked for 5 years as an engineer.) at the local University.",
        [
            "He teaches science (He previously worked for 5 years as an engineer.) at the local University."
        ],
    ),
    (
        "Her email is Jane.Doe@example.com. I sent her an email.",
        ["Her email is Jane.Doe@example.com.", "I sent her an email."],
    ),
    (
        "The site is: https://www.example.50.com/new-site/awesome_content.html. Please check it out.",
        [
            "The site is: https://www.example.50.com/new-site/awesome_content.html.",
            "Please check it out.",
        ],
    ),
    (
        "She turned to him, 'This is great,' she said.",
        ["She turned to him, 'This is great,' she said."],
    ),
    (
        'She turned to him, "This is great," she said.',
        ['She turned to him, "This is great," she said.'],
    ),
    (
        'She turned to him, "This is great." She held the book out to show him.',
        ['She turned to him, "This is great."', "She held the book out to show him."],
    ),
    ("Hello!! Long time no see.", ["Hello!!", "Long time no see."]),
    ("Hello?? Who is there?", ["Hello??", "Who is there?"]),
    ("Hello!? Is that you?", ["Hello!?", "Is that you?"]),
    ("Hello?! Is that you?", ["Hello?!", "Is that you?"]),
    (
        "1.) The first item 2.) The second item",
        ["1.) The first item", "2.) The second item"],
    ),
    (
        "1.) The first item. 2.) The second item.",
        ["1.) The first item.", "2.) The second item."],
    ),
    (
        "1) The first item. 2) The second item.",
        ["1) The first item.", "2) The second item."],
    ),
    (
        "1. The first item 2. The second item",
        ["1. The first item", "2. The second item"],
    ),
    (
        "1. The first item. 2. The second item.",
        ["1. The first item.", "2. The second item."],
    ),
    (
        "• 9. The first item • 10. The second item",
        ["• 9. The first item", "• 10. The second item"],
    ),
    (
        "a. The first item b. The second item c. The third list item",
        ["a. The first item", "b. The second item", "c. The third list item"],
    ),
    (
        "You can find it at N°. 1026.253.553. That is where the treasure is.",
        ["You can find it at N°. 1026.253.553.", "That is where the treasure is."],
    ),
    (
        "She works at Yahoo! in the accounting department.",
        ["She works at Yahoo! in the accounting department."],
    ),
    (
        "We make a good team, you and I. Did you see Albert I. Jones yesterday?",
        ["We make a good team, you and I.", "Did you see Albert I. Jones yesterday?"],
    ),
    (
        "Thoreau argues that by simplifying one’s life, “the laws of the universe will appear less complex. . . .”",
        [
            "Thoreau argues that by simplifying one’s life, “the laws of the universe will appear less complex. . . .”"
        ],
    ),
    (
        """"Bohr [...] used the analogy of parallel stairways [...]" (Smith 55).""",
        ['"Bohr [...] used the analogy of parallel stairways [...]" (Smith 55).'],
    ),
    (
        "If words are left off at the end of a sentence, and that is all that is omitted, indicate the omission with ellipsis marks (preceded and followed by a space) and then indicate the end of the sentence with a period . . . . Next sentence.",
        [
            "If words are left off at the end of a sentence, and that is all that is omitted, indicate the omission with ellipsis marks (preceded and followed by a space) and then indicate the end of the sentence with a period . . . .",
            "Next sentence.",
        ],
    ),
    (
        "I never meant that.... She left the store.",
        ["I never meant that....", "She left the store."],
    ),
    (
        "I wasn’t really ... well, what I mean...see . . . what I'm saying, the thing is . . . I didn’t mean it.",
        [
            "I wasn’t really ... well, what I mean...see . . . what I'm saying, the thing is . . . I didn’t mean it."
        ],
    ),
    (
        "One further habit which was somewhat weakened . . . was that of combining words into self-interpreting compounds. . . . The practice was not abandoned. . . .",
        [
            "One further habit which was somewhat weakened . . . was that of combining words into self-interpreting compounds. . . .",
            "The practice was not abandoned. . . .",
        ],
    ),

    # ── Additions: Not from pysbd ──

    # Basic punctuation
    (
        "Hello world. How are you? I'm fine.",
        ["Hello world.", "How are you?", "I'm fine."],
    ),
    (
        "Did you remove num 2. Put it back.",
        ["Did you remove num 2.", "Put it back."],
    ),

    # Common abbreviations
    (
        "I need you to find 3 items, e.g. a hat, a coat, and a bag.",
        ["I need you to find 3 items, e.g. a hat, a coat, and a bag."],
    ),
    (
        "The agreement was signed by A.B. Holdings Ltd. in 2024",
        ["The agreement was signed by A.B. Holdings Ltd. in 2024"],
    ),
    (
        "The temperature reached 37.5°C at 6 a.m. on Tue., Feb. 4.",
        ["The temperature reached 37.5°C at 6 a.m. on Tue., Feb. 4."],
    ),
    (
        "Our office is at 1600 Pennsylvania Ave. Hours are 9:00 a.m. to 5:00 p.m.",
        ["Our office is at 1600 Pennsylvania Ave.", "Hours are 9:00 a.m. to 5:00 p.m."],
    ),
    (
        "I'll see you on Fri., Feb. 14th.",
        ["I'll see you on Fri., Feb. 14th."],
    ),
    (
        "The report was published in Dec. It was approved by Prof. Smith and Dr. Jones.",
        [
            "The report was published in Dec.",
            "It was approved by Prof. Smith and Dr. Jones.",
        ],
    ),
    (
        "Mr. Smith lives on Hwy. 7 near Ave. Central.",
        ["Mr. Smith lives on Hwy. 7 near Ave. Central."],
    ),
    (
        "The delivery van broke down right in front of Sunset Blvd. The driver called a tow truck.",
        [
            "The delivery van broke down right in front of Sunset Blvd.",
            "The driver called a tow truck.",
        ],
    ),
    (
        "The meeting is at 2 p.m. Please be on time.",
        ["The meeting is at 2 p.m.", "Please be on time."],
    ),
    (
        "Q. What is his name? A. His name is Alfred E. Sloan.",
        ["Q. What is his name?", "A. His name is Alfred E. Sloan."],
    ),
    ("The meeting is at 9 a.m. Monday", ["The meeting is at 9 a.m. Monday"]),
    (
        "The meeting is at 2 p.m. Martin called.",
        ["The meeting is at 2 p.m.", "Martin called."],
    ),
    (
        "Trying to get back to Com. & Adm. through the most direct path in the dark.",
        ["Trying to get back to Com. & Adm. through the most direct path in the dark."],
    ),

    # Academic citations
    (
        "The proof is shown in eq. (7) and ex. IV",
        ["The proof is shown in eq. (7) and ex. IV"],
    ),
    (
        "See fig. 2 in vol. 3, ch. 4, pp. 18-22.",
        ["See fig. 2 in vol. 3, ch. 4, pp. 18-22."],
    ),
    (
        "Smith et al. (2020) found significant results: 11.5% improvement vs. V-TSMixer.",
        ["Smith et al. (2020) found significant results: 11.5% improvement vs. V-TSMixer."],
    ),
    (
        "As shown in previous work (Smith, 2020; Jones, 2021), the trend continues.",
        ["As shown in previous work (Smith, 2020; Jones, 2021), the trend continues."],
    ),
    (
        '"The results were conclusive" (Smith, 2020, p. 15). Further analysis confirmed this.',
        [
            '"The results were conclusive" (Smith, 2020, p. 15).',
            "Further analysis confirmed this.",
        ],
    ),
    (
        "As shown in pp. [55-60], the results are significant. This confirms our hypothesis.",
        ["As shown in pp. [55-60], the results are significant.", "This confirms our hypothesis."],
    ),
    (
        "See sec. [2.1] for details. The methodology is described there.",
        ["See sec. [2.1] for details.", "The methodology is described there."],
    ),
    (
        "Smith (2020) argued that [...] the trend was significant. Jones (2021) disagreed.",
        ["Smith (2020) argued that [...] the trend was significant.", "Jones (2021) disagreed."],
    ),
    (
        "...noise levels, etc. (Woo et al., 2024), and more.",
        ["...noise levels, etc. (Woo et al., 2024), and more."],
    ),
    (
        "As shown in Figs. S3, S16b and S2, all membranes passed.",
        ["As shown in Figs. S3, S16b and S2, all membranes passed."],
    ),
    (
        "Decoder-only v.s. Encoder-only. Next sentence.",
        ["Decoder-only v.s. Encoder-only.", "Next sentence."],
    ),

    # Scientific units
    (
        "Each tick denotes an increase of 100 meV. Each data point follows.",
        ["Each tick denotes an increase of 100 meV.", "Each data point follows."],
    ),
    (
        "The frequency was 20 MHz. The receiver locked.",
        ["The frequency was 20 MHz.", "The receiver locked."],
    ),
    (
        "The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.",
        ["The voltage was 0.5 V.", "The current reached 2.5 A.", "This exceeded expectations.",],
    ),

    # Adjacent parentheticals and nested closing delimiters (fix for #375)
    (
        "Anomaly Transformer (A.T.) (Xu et al., 2022), MEMTO (Song et al., 2024).",
        ["Anomaly Transformer (A.T.) (Xu et al., 2022), MEMTO (Song et al., 2024)."],
    ),
    (
        'He wrote, ("Really?") I answered "Are you serious?".',
        ['He wrote, ("Really?")', 'I answered "Are you serious?".'],
    ),

    # Contiguous terminators
    ("Hello ! ! ! !", ["Hello ! ! ! !"]),
    ("Hello!? !! ?! Is that you?", ["Hello!? !! ?!", "Is that you?"]),

    # Ellipsis
    (
        '"How could we miss this!..." Mark shouted, slamming his hand on the desk.',
        [
            '"How could we miss this!..."',
            "Mark shouted, slamming his hand on the desk.",
        ],
    ),
    (
        "We found a memory leak in the C# wrapper.... It was subtle.",
        ["We found a memory leak in the C# wrapper....", "It was subtle."],
    ),
    (
        "What I'm saying, the thing is . . . I didn't mean it.",
        ["What I'm saying, the thing is . . . I didn't mean it."],
    ),

    # Exclamation-safe words
    (
        "We spent the afternoon playing Adopt Me! on the computer while eating Chips Ahoy! cookies.",
        [
            "We spent the afternoon playing Adopt Me! on the computer while eating Chips Ahoy! cookies."
        ],
    ),
    (
        "My dad logged into Yahoo! finance to check on Yum! Brands stock performance before dinner.",
        [
            "My dad logged into Yahoo! finance to check on Yum! Brands stock performance before dinner."
        ],
    ),
    ("Yahoo! The server is down.", ["Yahoo!", "The server is down."]),

    # Parentheses and quotes
    (
        "(See Fig. 4. This outlines the memory layout.) The engine executes next.",
        ["(See Fig. 4. This outlines the memory layout.)", "The engine executes next."],
    ),
    (
        'She turned to him, "This is great." she said.',
        ['She turned to him, "This is great." she said.'],
    ),
    (
        "'Is this okay?' she said.",
        ["'Is this okay?' she said."],
    ),
    (
        "Can you believe how much money he has made from his Where's Wally? series of books (published in the US as Where's Waldo?)?",
        [
            "Can you believe how much money he has made from his Where's Wally? series of books (published in the US as Where's Waldo?)?"
        ],
    ),
    (
        "According to his publisher, Smith bought the company in 1985 [or 1984?], but he wasn't active in its management until 1990.",
        [
            "According to his publisher, Smith bought the company in 1985 [or 1984?], but he wasn't active in its management until 1990."
        ],
    ),
    (
        'Then he stop. "wait" he said',
        ["Then he stop.", '"wait" he said'],
    ),
    (
        "The letter concluded with a simple warning: 'Do not follow me.' Then she left.",
        [
            "The letter concluded with a simple warning: 'Do not follow me.'",
            "Then she left.",
        ],
    ),
    (
        'He said: "First sentence. Second sentence." Then done.',
        ['He said: "First sentence. Second sentence."', "Then done."],
    ),
    (
        "She replied `sure.` Then he said ``okay.`` She replied ''OK?'' They both smiled.",
        ["She replied `sure.`", "Then he said ``okay.``", "She replied ''OK?''", "They both smiled."],
    ),

    # Ellipsis
    (
        "The project (Sinta) was nearing completion... or so we thought.",
        ["The project (Sinta) was nearing completion... or so we thought."],
    ),
    (
        "One further habit ... compounds. . . . The practice was not abandoned.",
        ["One further habit ... compounds. . . .", "The practice was not abandoned."],
    ),
    (
        "Why Complex Carbohydrates............... 19",
        ["Why Complex Carbohydrates............... 19"],
    ),

    # Decimal in time
    (
        "Life expectancy for Black women was 77.5 years in 2008.",
        ["Life expectancy for Black women was 77.5 years in 2008."],
    ),
    (
        "The LM's Descent Propulsion System began a 29-second burn at 109:23:39.9 to move the craft to the lower orbit,",
        [
            "The LM's Descent Propulsion System began a 29-second burn at 109:23:39.9 to move the craft to the lower orbit,"
        ],
    ),

    # Not a list (fix for #52)
    (
        "I really want letter A. I know that I asked you for the B. I changed my mind.",
        ["I really want letter A.", "I know that I asked you for the B.", "I changed my mind."],
    ),
    (
        "You are going to the store, and so am I. We can go together.",
        ["You are going to the store, and so am I.", "We can go together."],
    ),
    (
        "Note. The file is ready.",
        ["Note.", "The file is ready."],
    ),

    # Abbreviations heavy
    (
        "Authors: N. Ko, Y. B. Go, S. B. Choi, E. Choi, A. Yazaydin, B. Lee, C. Chen wrote it.",
        ["Authors: N. Ko, Y. B. Go, S. B. Choi, E. Choi, A. Yazaydin, B. Lee, C. Chen wrote it."],
    ),

    # Mixed language
    (
        "我喜欢AI。 It is useful",
        ["我喜欢AI。", "It is useful"],
    ),
    (
        "The meeting is at 2 p.m. 请别迟到。",
        ["The meeting is at 2 p.m.", "请别迟到。"],
    ),
    (
        "那个会议在下午两点。 Please don't be late!",
        ["那个会议在下午两点。", "Please don't be late!"],
    ),

    # Others
    (
        "<b>Run!</b> He yelled with all his strenght.",
        ["<b>Run!</b>", "He yelled with all his strenght."],
    ),
    (
        "### 1. The Regex Breakdown\n### 2. Metric Interpretation",
        ["### 1. The Regex Breakdown", "### 2. Metric Interpretation"],
    ),
    (
        "Have you heard of the new library. it's maverlous! i love it. you'll love it too.",
        ["Have you heard of the new library.", "it's maverlous!", "i love it.", "you'll love it too."],
    ),
    (
        "I don't know why he mentioned that ref. It was clearly fake.",
        ["I don't know why he mentioned that ref.", "It was clearly fake."],
    ),
    (
        "a. Alpha b. Betha c. Gamma",
        ["a. Alpha", "b. Betha", "c. Gamma"],
    ),
]
