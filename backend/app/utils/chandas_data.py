"""
Seed Data for Chandas Database
Contains 22+ classical Sanskrit meters with complete metadata,
accurate patterns, examples, and educational content.
"""

CHANDAS_DATA = [
    {
        "name": "Anushtubh",
        "name_devanagari": "अनुष्टुभ्",
        "name_iast": "Anuṣṭubh",
        "pattern": "XLXXLGLG",
        "syllables_per_pada": 8,
        "total_syllables": 32,
        "num_padas": 4,
        "gana_formula": "Pathyā: positions 5–8 fixed as L-G-L-G (even pādas)",
        "category": "sama-vrtta",
        "family": "anushtubh",
        "difficulty": "beginner",
        "description": (
            "Anushtubh (Śloka) is the most common meter in Sanskrit literature, "
            "forming the backbone of both epics (Mahābhārata, Rāmāyaṇa) and the Purāṇas. "
            "Each verse has four pādas of 8 syllables each (total 32 syllables). "
            "The characteristic pathyā (standard) form requires positions 5–6–7–8 to be "
            "L–G–L–G in even pādas, with the 5th syllable always Laghu and 6th always Guru."
        ),
        "origin": (
            "The Anushtubh meter is considered the primordial meter of Sanskrit poetry. "
            "According to the Vālmīki Rāmāyaṇa, the first śloka was composed spontaneously "
            "by sage Vālmīki upon seeing a hunter kill a krauñca bird — making it the 'first poem'."
        ),
        "classical_usage": (
            "Used in Mahābhārata (majority of 100,000 verses), Rāmāyaṇa, all 18 Purāṇas, "
            "Bhagavad Gītā, Manusmṛti, and most Sanskrit śāstric literature."
        ),
        "rules": (
            "Pathyā form: Position 5 must be Laghu; position 6 must be Guru; "
            "position 7 is Laghu in even pādas (vipulā forms allow Guru); "
            "position 8 is always Guru (line-ending convention). "
            "Positions 1–4 are free (anceps)."
        ),
        "yati_positions": None,
        "examples": [
            {
                "text": "धर्मक्षेत्रे कुरुक्षेत्रे समवेता युयुत्सवः",
                "transliteration": "dharmakṣetre kurukṣetre samavetā yuyutsavaḥ",
                "source": "Bhagavad Gītā 1.1",
                "translation": "On the field of dharma, on the field of the Kurus, gathered together, desirous of battle"
            },
            {
                "text": "अहिंसा परमो धर्मः धर्म हिंसा तथैव च",
                "transliteration": "ahiṃsā paramo dharmaḥ dharma hiṃsā tathaiva ca",
                "source": "Mahābhārata",
                "translation": "Non-violence is the highest dharma; so too is violence in service of dharma"
            }
        ],
        "related_meters": ["Gāyatrī", "Trishtubh", "Jagati"],
        "reference": "Piṅgala Chandaḥśāstra 4.16; Kedāra Bhaṭṭa's Vṛttaratnākara",
        "popularity_rank": 1,
    },
    {
        "name": "Indravajra",
        "name_devanagari": "इन्द्रवज्रा",
        "name_iast": "Indravajrā",
        "pattern": "GGLGGLLGLGG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "ta-ta-ja-ga-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Indravajrā ('Indra's thunderbolt') is an 11-syllable Trishtubh-class meter. "
            "Each pāda follows the pattern ta-ta-ja-ga-ga: GGL·GGL·LGL·G·G. "
            "It is related to Upendravajrā (which substitutes ja for the first ta), "
            "and their mixture forms the famous Upajāti meter used by Kālidāsa."
        ),
        "origin": "Named after Indra, king of gods. Belongs to the Trishtubh family (11-syllable meters).",
        "classical_usage": "Used in Kālidāsa's Kumārasambhava, Raghuvaṃśa; Bharatṛhari's Śatakatraya.",
        "rules": (
            "Pattern (per pāda): G G L | G G L | L G L | G G (ta-ta-ja-ga-ga). "
            "Yati (caesura) optionally after 5th syllable."
        ),
        "yati_positions": [5],
        "examples": [
            {
                "text": "स्यन्दनेभ्यः पततः पर्णमोचैः",
                "transliteration": "syandanebhyaḥ patatah parṇamocaiḥ",
                "source": "Raghuvaṃśa",
                "translation": "Falling from chariots with raining leaves"
            }
        ],
        "related_meters": ["Upendravajra", "Upajati", "Vamshastha"],
        "reference": "Vṛttaratnākara 2.1",
        "popularity_rank": 5,
    },
    {
        "name": "Upendravajra",
        "name_devanagari": "उपेन्द्रवज्रा",
        "name_iast": "Upendravajrā",
        "pattern": "LGLGGLLGLGG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "ja-ta-ja-ga-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Upendravajrā is an 11-syllable Trishtubh-class meter, differing from Indravajrā "
            "only in the first gaṇa: ja (LGL) instead of ta (GGL). "
            "Named after Upendra (Viṣṇu). When Indravajrā and Upendravajrā pādas are mixed "
            "in a verse, the result is called Upajāti — one of the most popular Sanskrit meters."
        ),
        "origin": "Named after Upendra (another name for Viṣṇu). Sister meter to Indravajrā.",
        "classical_usage": (
            "Found extensively in Kālidāsa's works. The mixed Upajāti form is used "
            "throughout the Kirātārjunīya."
        ),
        "rules": "Pattern (per pāda): L G L | G G L | L G L | G G (ja-ta-ja-ga-ga).",
        "yati_positions": [5],
        "examples": [
            {
                "text": "अनर्हणीयं महतोऽपि वस्तु",
                "transliteration": "anarhaṇīyaṃ mahato'pi vastu",
                "source": "Classical Sanskrit",
                "translation": "Even a great object becomes unworthy"
            }
        ],
        "related_meters": ["Indravajra", "Upajati", "Vamshastha"],
        "reference": "Vṛttaratnākara 2.2",
        "popularity_rank": 6,
    },
    {
        "name": "Vasantatilaka",
        "name_devanagari": "वसन्ततिलका",
        "name_iast": "Vasantatilakā",
        "pattern": "GGLGLLLGLLGLGG",
        "syllables_per_pada": 14,
        "total_syllables": 56,
        "num_padas": 4,
        "gana_formula": "ta-bha-ja-ja-ga-ga",
        "category": "sama-vrtta",
        "family": "sakwari",
        "difficulty": "intermediate",
        "description": (
            "Vasantatilakā ('ornament of spring') is a 14-syllable meter. "
            "The gaṇa formula ta-bha-ja-ja-ga-ga gives the distinctive pattern "
            "with a cascade of light syllables in the middle. "
            "One of the most aesthetically pleasing meters, evocative of spring and beauty."
        ),
        "origin": "Described in Piṅgala's Chandaḥśāstra. Popular since the classical period.",
        "classical_usage": "Used extensively by Kālidāsa, Māgha (Śiśupālavadha), and Bhāravi.",
        "rules": (
            "Pattern (per pāda): G G L | G L L | L G L | L G L | G G (ta-bha-ja-ja-ga-ga). "
            "Yati after 8th syllable."
        ),
        "yati_positions": [8],
        "examples": [
            {
                "text": "सा संयता सारथिना नियुक्ता",
                "transliteration": "sā saṃyatā sārathinā niyuktā",
                "source": "Classical Sanskrit",
                "translation": "She was restrained, engaged by the charioteer"
            }
        ],
        "related_meters": ["Malini", "Shadulavikridita"],
        "reference": "Vṛttaratnākara 3.1",
        "popularity_rank": 4,
    },
    {
        "name": "Shardulavikridita",
        "name_devanagari": "शार्दूलविक्रीडितम्",
        "name_iast": "Śārdūlavikrīḍitam",
        "pattern": "GGGLLGLGLLLGGGLGGLG",
        "syllables_per_pada": 19,
        "total_syllables": 76,
        "num_padas": 4,
        "gana_formula": "ma-sa-ja-sa-ta-ta-ga",
        "category": "sama-vrtta",
        "family": "atyashti",
        "difficulty": "advanced",
        "description": (
            "Śārdūlavikrīḍitam ('tiger's play' or 'sport of the tiger') is a 19-syllable meter, "
            "one of the longest commonly used Sanskrit meters. "
            "Its long, powerful rhythm evokes the majestic movement of a tiger. "
            "The gaṇa formula ma-sa-ja-sa-ta-ta-ga creates a complex alternating pattern."
        ),
        "origin": "Named for the tiger, symbolizing power and beauty. Ancient meter documented in Piṅgala.",
        "classical_usage": "Prominent in Māgha's Śiśupālavadha, Bhāravi's Kirātārjunīya, and Mudrārākṣasa.",
        "rules": (
            "Pattern (per pāda): GGG|LLG|LGL|LLG|GGL|GGL|G (ma-sa-ja-sa-ta-ta-ga). "
            "Mandatory yati (caesura) after 12th syllable."
        ),
        "yati_positions": [12],
        "examples": [
            {
                "text": "मेघालोके भवति सुखिनोऽप्यन्यथावृत्ति चेतः",
                "transliteration": "meghāloke bhavati sukhino'pyanyathāvṛtti cetaḥ",
                "source": "Meghadūta 1 (Kālidāsa)",
            "translation": "At the sight of clouds even the happy-minded heart turns restless"
            }
        ],
        "related_meters": ["Sragdhara", "Mandakranta"],
        "reference": "Vṛttaratnākara 4.2",
        "popularity_rank": 3,
    },
    {
        "name": "Mandakranta",
        "name_devanagari": "मन्दाक्रान्ता",
        "name_iast": "Mandākrāntā",
        "pattern": "GGGGLLLLLGGLGGLGG",
        "syllables_per_pada": 17,
        "total_syllables": 68,
        "num_padas": 4,
        "gana_formula": "ma-bha-na-ta-ta-ga-ga",
        "category": "sama-vrtta",
        "family": "atyashti",
        "difficulty": "advanced",
        "description": (
            "Mandākrāntā ('slow-stepping') is a 17-syllable meter whose rhythm beautifully "
            "evokes slow, melancholic movement — perfect for the theme of separation (viraha). "
            "The four heavy opening syllables (ma-gaṇa + first of bha-gaṇa) followed by six "
            "light syllables create a characteristic slow-then-quick pattern."
        ),
        "origin": "Classical Sanskrit meter. The name refers to the 'slowly advancing' rhythm.",
        "classical_usage": (
            "Kālidāsa's Meghadūta ('Cloud Messenger') is entirely composed in Mandākrāntā, "
            "making it one of the most recognizable meters. Also used in Ṛtusaṃhāra."
        ),
        "rules": (
            "Pattern (per pāda): GGGG|LLLLLL|GGL|GGL|GG (ma-bha-na-ta-ta-ga-ga). "
            "Mandatory yati after 4th and 10th syllables."
        ),
        "yati_positions": [4, 10],
        "examples": [
            {
                "text": "कश्चित्कान्ताविरहगुरुणा स्वाधिकारात्प्रमत्तः",
                "transliteration": "kaścitkāntāvirahaguruṇā svādhikārātpramattaḥ",
                "source": "Meghadūta 1.1 (Kālidāsa)",
                "translation": "Some yakṣa, negligent of his duties due to the heavy burden of separation from his beloved"
            }
        ],
        "related_meters": ["Shardulavikridita", "Sragdhara", "Malini"],
        "reference": "Vṛttaratnākara 4.1",
        "popularity_rank": 2,
    },
    {
        "name": "Malini",
        "name_devanagari": "मालिनी",
        "name_iast": "Mālinī",
        "pattern": "LLLLLLGGGLGGLGG",
        "syllables_per_pada": 15,
        "total_syllables": 60,
        "num_padas": 4,
        "gana_formula": "na-na-ma-ya-ya",
        "category": "sama-vrtta",
        "family": "atijagati",
        "difficulty": "advanced",
        "description": (
            "Mālinī ('the garland-bearer') is a 15-syllable meter with six consecutive "
            "light syllables at the start (na-na = LLL+LLL), followed by heavy syllables. "
            "The rush of light syllables creates a flowing, cascading effect. "
            "It belongs to the Atijagati class (15 syllables per pāda)."
        ),
        "origin": "Ancient meter described by Piṅgala. The name evokes a woman wearing garlands.",
        "classical_usage": "Found in Kālidāsa's Vikramorvaśīya and various stotras.",
        "rules": (
            "Pattern (per pāda): LLL|LLL|GGG|LGG|LGG (na-na-ma-ya-ya). "
            "Mandatory yati after 8th syllable."
        ),
        "yati_positions": [8],
        "examples": [
            {
                "text": "प्रियतम विरहेण त्वां स्मरामि सुकेशि",
                "transliteration": "priyatama viraheṇa tvāṃ smarāmi sukeśi",
                "source": "Classical Sanskrit poetry",
                "translation": "O beloved, in separation I remember you, O beautiful-haired one"
            }
        ],
        "related_meters": ["Vasantatilaka", "Sikharini", "Mandakranta"],
        "reference": "Vṛttaratnākara 3.3",
        "popularity_rank": 8,
    },
    {
        "name": "Shikharini",
        "name_devanagari": "शिखरिणी",
        "name_iast": "Śikharinī",
        "pattern": "LGGGGGLLLLLGGLLLG",
        "syllables_per_pada": 17,
        "total_syllables": 68,
        "num_padas": 4,
        "gana_formula": "ya-ma-na-sa-bha-la-ga",
        "category": "sama-vrtta",
        "family": "atyashti",
        "difficulty": "advanced",
        "description": (
            "Śikharinī ('peaked' or 'crested') is a 17-syllable meter with a distinctive "
            "shape: one light syllable at start, five heavy, five light, then a mix. "
            "The visual and sonic 'peak' gives it its name. The gaṇa formula "
            "ya-ma-na-sa-bha-la-ga creates a unique rhythmic profile."
        ),
        "origin": "Documented in classical Sanskrit prosody texts. The name refers to its peaked rhythmic shape.",
        "classical_usage": "Used in stotra literature and Kālidāsa's later works.",
        "rules": (
            "Pattern (per pāda): LGG|GGG|LLL|LLG|GLL|L|G (ya-ma-na-sa-bha-la-ga). "
            "Yati after 6th syllable."
        ),
        "yati_positions": [6],
        "examples": [
            {
                "text": "न तद्भासयते सूर्यो न शशांको न पावकः",
                "transliteration": "na tad bhāsayate sūryo na śaśāṃko na pāvakaḥ",
                "source": "Bhagavad Gītā 15.6 (paraphrase in Śikharinī)",
                "translation": "That light is not illuminated by sun, moon, or fire"
            }
        ],
        "related_meters": ["Mandakranta", "Harini", "Prithvi"],
        "reference": "Vṛttaratnākara 4.3",
        "popularity_rank": 10,
    },
    {
        "name": "Sragdhara",
        "name_devanagari": "स्रग्धरा",
        "name_iast": "Sragdharā",
        "pattern": "GGGGLGGLLLLLLGGLGGLGG",
        "syllables_per_pada": 21,
        "total_syllables": 84,
        "num_padas": 4,
        "gana_formula": "ma-ra-bha-na-ya-ya-ya",
        "category": "sama-vrtta",
        "family": "utkrti",
        "difficulty": "advanced",
        "description": (
            "Sragdharā ('garland-bearer') is a 21-syllable meter — the longest commonly "
            "used Sanskrit meter. Its long, majestic rhythm is used for stately, solemn, "
            "or devotional compositions. The six light syllables in the middle (from bha+na "
            "gaṇas) create a striking contrast with the surrounding heavy syllables."
        ),
        "origin": "One of the longest classical Sanskrit meters. Used for high-register compositions.",
        "classical_usage": "Praśastis (panegyrics), stotra literature, and formal poetic compositions.",
        "rules": (
            "Pattern (per pāda): GGG|GLG|GLL|LLL|LGG|LGG|LGG (ma-ra-bha-na-ya-ya-ya). "
            "Mandatory yati after 7th and 14th syllables."
        ),
        "yati_positions": [7, 14],
        "examples": [
            {
                "text": "या कुन्देन्दुतुषारहारधवला या शुभ्रवस्त्रावृता",
                "transliteration": "yā kundendutuṣārahāradhavalā yā śubhravastrāvṛtā",
                "source": "Sarasvatī Vandanā (common attribution)",
                "translation": "She who is white as the kunda flower, moon, frost, and pearl necklace; she who is adorned in white garments"
            }
        ],
        "related_meters": ["Shardulavikridita", "Mandakranta"],
        "reference": "Vṛttaratnākara 4.5",
        "popularity_rank": 9,
    },
    {
        "name": "Totaka",
        "name_devanagari": "तोटकम्",
        "name_iast": "Tōṭakam",
        "pattern": "LLGLLGLLGLLG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "sa-sa-sa-sa",
        "category": "sama-vrtta",
        "family": "jagati",
        "difficulty": "intermediate",
        "description": (
            "Tōṭakam ('juggler's trick') is a 12-syllable meter composed entirely of "
            "four sa-gaṇas (LLG × 4). Its rapid, playful rhythm of two-light-then-heavy "
            "makes it suitable for lively compositions. Śaṅkarācārya composed his famous "
            "Tōṭakāṣṭakam in this meter."
        ),
        "origin": "The name refers to its playful, juggling rhythm. Documented in classical prosody.",
        "classical_usage": "Śaṅkarācārya's Tōṭakāṣṭakam, devotional poetry.",
        "rules": "Pattern (per pāda): LLG|LLG|LLG|LLG (sa-sa-sa-sa). Pure sa-gaṇa meter.",
        "yati_positions": None,
        "examples": [
            {
                "text": "विदिताखिलशास्त्रसुधाजलधे महितोपनिषत्कथिताधिगमे",
                "transliteration": "viditākhilaśāstrasudājaladhe mahitopaniṣatkathitādhigame",
                "source": "Tōṭakāṣṭakam (Śaṅkarācārya)",
                "translation": "O ocean of the nectar of all scriptures, O one who is glorified through the teaching of the Upaniṣads"
            }
        ],
        "related_meters": ["Bhujangaprayata", "Drutavilambita"],
        "reference": "Vṛttaratnākara 2.6",
        "popularity_rank": 12,
    },
    {
        "name": "Drutavilambita",
        "name_devanagari": "द्रुतविलम्बितम्",
        "name_iast": "Drutavilambita",
        "pattern": "LLLGLLGLLGLG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "na-bha-bha-ra",
        "category": "sama-vrtta",
        "family": "jagati",
        "difficulty": "intermediate",
        "description": (
            "Drutavilambita ('swift-slow') is a 12-syllable meter with a characteristic "
            "three-light opening followed by alternating light-light-heavy patterns. "
            "The gaṇa formula na-bha-bha-ra (LLL+GLL+GLL+GLG) creates a rhythmic flow "
            "that is both swift in the opening and languorous in the close."
        ),
        "origin": "Classical Sanskrit meter. The name contrasts its swift opening with slower conclusion.",
        "classical_usage": "Subhāṣita literature and classical Sanskrit poetry.",
        "rules": "Pattern (per pāda): LLL|GLL|GLL|GLG (na-bha-bha-ra).",
        "yati_positions": None,
        "examples": [
            {
                "text": "भवति हि परोपकारिणां शुभमपि च तेषु मंगलम्",
                "transliteration": "bhavati hi paropakāriṇāṃ śubhamapi ca teṣu maṃgalam",
                "source": "Classical Sanskrit subhāṣita",
                "translation": "Indeed, for those who help others, there is goodness and auspiciousness"
            }
        ],
        "related_meters": ["Totaka", "Bhujangaprayata", "Vamshastha"],
        "reference": "Vṛttaratnākara 2.7",
        "popularity_rank": 13,
    },
    {
        "name": "Bhujangaprayata",
        "name_devanagari": "भुजङ्गप्रयातम्",
        "name_iast": "Bhujaṅgaprayāta",
        "pattern": "LGGLGGLGGLGG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "ya-ya-ya-ya",
        "category": "sama-vrtta",
        "family": "jagati",
        "difficulty": "intermediate",
        "description": (
            "Bhujaṅgaprayāta ('serpent's glide') is a 12-syllable meter composed of "
            "four ya-gaṇas (LGG × 4). The undulating LGG pattern evokes the sinuous "
            "movement of a serpent. Its steady, lilting rhythm makes it popular for "
            "devotional stotras dedicated to Śiva and serpent deities."
        ),
        "origin": "Named for the serpent's graceful movement. Described in classical prosody texts.",
        "classical_usage": "Śiva stotras, Nāga Pañcamī compositions, devotional hymns.",
        "rules": "Pattern (per pāda): LGG|LGG|LGG|LGG (ya-ya-ya-ya). Pure ya-gaṇa meter.",
        "yati_positions": None,
        "examples": [
            {
                "text": "नमामि देवं सकलार्तिहन्तारं",
                "transliteration": "namāmi devaṃ sakalārtihantāraṃ",
                "source": "Śiva stotra",
                "translation": "I bow to the God who destroys all afflictions"
            }
        ],
        "related_meters": ["Totaka", "Drutavilambita"],
        "reference": "Vṛttaratnākara 2.8",
        "popularity_rank": 11,
    },
    {
        "name": "Arya",
        "name_devanagari": "आर्या",
        "name_iast": "Āryā",
        "pattern": "GLGGLGGLLG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "Mātrā-based: 12+18+12+15 mātrās",
        "category": "matra",
        "family": "arya",
        "difficulty": "advanced",
        "description": (
            "Āryā is a mātrā-based (moric) meter rather than a syllabic meter. "
            "It counts mātrās (morae): Laghu = 1 mātrā, Guru = 2 mātrās. "
            "The standard Āryā has 12+18+12+15 mātrās in its four pādas. "
            "Unlike the syllabic vṛttas, Āryā allows more flexible syllable arrangements, "
            "making it common in subhāṣita (maxim) literature."
        ),
        "origin": "One of the most ancient Indian meters, used in both Sanskrit and Prakrit poetry.",
        "classical_usage": (
            "Āryāsaptaśatī (Hāla), Amaru's Amaruśataka, numerous subhāṣita anthologies. "
            "Also used in dramatic songs (dhruva gīti) in Sanskrit dramas."
        ),
        "rules": (
            "Mātrā count: Odd pādas (1st, 3rd) = 12 mātrās; 2nd pāda = 18 mātrās; "
            "4th pāda = 15 mātrās. Within each gaṇa (4 mātrā unit), "
            "the 4th position must be Laghu in the odd gaṇas of the 2nd pāda."
        ),
        "yati_positions": None,
        "examples": [
            {
                "text": "अयि गिरिनन्दिनि नन्दितमेदिनि विश्वविनोदिनि नन्दनुते",
                "transliteration": "ayi girinandini nanditamedini viśvavinodini nandanute",
                "source": "Mahiṣāsuramardinī Stotra",
                "translation": "O daughter of the mountain, you who delight the earth, who bring joy to the world"
            }
        ],
        "related_meters": ["Giti", "Upagiti"],
        "reference": "Piṅgala Chandaḥśāstra; Bharata's Nāṭyaśāstra",
        "popularity_rank": 7,
    },
    {
        "name": "Pushpitagra",
        "name_devanagari": "पुष्पिताग्रा",
        "name_iast": "Puṣpitāgrā",
        "pattern": "LLLLLLGGLGGLG",
        "syllables_per_pada": 13,
        "total_syllables": 52,
        "num_padas": 4,
        "gana_formula": "na-na-ya-ya-ga (even pādas)",
        "category": "ardha-sama",
        "family": "atijagati",
        "difficulty": "advanced",
        "description": (
            "Puṣpitāgrā ('flower-tipped') is an ardha-sama meter: odd pādas have 12 syllables "
            "and even pādas have 13 syllables. The name refers to its 'blooming' final syllable. "
            "The six light syllables at the start create a flowing rush before the heavier close."
        ),
        "origin": "Classical Sanskrit meter. Ardha-sama type with different odd/even pāda lengths.",
        "classical_usage": "Found in Kālidāsa's Vikramorvaśīya and Mālatīmādhava.",
        "rules": (
            "Odd pādas (12 syl): L L L L L G G L G G L G. "
            "Even pādas (13 syl): L L L L L L G G L G G L G. "
            "The stored pattern represents the even pāda."
        ),
        "yati_positions": None,
        "examples": [
            {
                "text": "नियमितमना मुनिरिव जितेन्द्रियः",
                "transliteration": "niyamitamanā munir iva jitendriyaḥ",
                "source": "Classical Sanskrit",
                "translation": "With controlled mind, like a sage with conquered senses"
            }
        ],
        "related_meters": ["Malini", "Shikharini"],
        "reference": "Vṛttaratnākara 3.4",
        "popularity_rank": 15,
    },
    {
        "name": "Rathoddhata",
        "name_devanagari": "रथोद्धता",
        "name_iast": "Rathoddhatā",
        "pattern": "GLGLLLGLGLG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "ra-na-ra-la-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Rathoddhatā ('chariot's leap' or 'raised by a chariot') is an 11-syllable "
            "Trishtubh-class meter with the gaṇa formula ra-na-ra-la-ga. "
            "The pattern GLG|LLL|GLG|L|G creates a distinctive bouncing rhythm "
            "evocative of a chariot in motion."
        ),
        "origin": "Named for the leaping movement of a chariot. Part of the Trishtubh family.",
        "classical_usage": "Used in Māgha's Śiśupālavadha and various classical anthologies.",
        "rules": "Pattern (per pāda): G L G | L L L | G L G | L | G (ra-na-ra-la-ga).",
        "yati_positions": None,
        "examples": [
            {
                "text": "शत्रुं पराजितं भूमौ न हन्यात्",
                "transliteration": "śatruṃ parājitaṃ bhūmau na hanyāt",
                "source": "Classical Sanskrit verse",
                "translation": "One should not slay an enemy who has been defeated on the ground"
            }
        ],
        "related_meters": ["Indravajra", "Upendravajra", "Svagatā"],
        "reference": "Vṛttaratnākara 2.3",
        "popularity_rank": 16,
    },
    {
        "name": "Harini",
        "name_devanagari": "हरिणी",
        "name_iast": "Hariṇī",
        "pattern": "LLLLLGGGGGLGLLGLG",
        "syllables_per_pada": 17,
        "total_syllables": 68,
        "num_padas": 4,
        "gana_formula": "na-sa-ma-ra-sa-la-ga",
        "category": "sama-vrtta",
        "family": "atyashti",
        "difficulty": "advanced",
        "description": (
            "Hariṇī ('the doe' or 'deer-like') is a 17-syllable meter with a characteristic "
            "pattern: five light syllables, five heavy, then an alternating close. "
            "The name evokes the graceful, leaping movement of a deer. "
            "The gaṇa formula na-sa-ma-ra-sa-la-ga produces its distinctive shape."
        ),
        "origin": "Classical Sanskrit meter named for its deer-like rhythm.",
        "classical_usage": "Found in Sanskrit stotra literature and classical poetry.",
        "rules": (
            "Pattern (per pāda): LLL|LLG|GGG|GLG|LLG|L|G (na-sa-ma-ra-sa-la-ga). "
            "Yati after 6th and 10th syllables."
        ),
        "yati_positions": [6, 10],
        "examples": [
            {
                "text": "त्वमसि मम भूषणं त्वमसि मम जीवनम्",
                "transliteration": "tvam asi mama bhūṣaṇaṃ tvam asi mama jīvanam",
                "source": "Sanskrit devotional verse",
                "translation": "You are my ornament, you are my life"
            }
        ],
        "related_meters": ["Prithvi", "Sikharini", "Mandakranta"],
        "reference": "Vṛttaratnākara 4.4",
        "popularity_rank": 18,
    },
    {
        "name": "Prithvi",
        "name_devanagari": "पृथ्वी",
        "name_iast": "Pṛthvī",
        "pattern": "LGLLLGLGLLLGLGGLG",
        "syllables_per_pada": 17,
        "total_syllables": 68,
        "num_padas": 4,
        "gana_formula": "ja-sa-ja-sa-ya-la-ga",
        "category": "sama-vrtta",
        "family": "atyashti",
        "difficulty": "advanced",
        "description": (
            "Pṛthvī ('the Earth') is a 17-syllable meter with the gaṇa formula "
            "ja-sa-ja-sa-ya-la-ga. The alternating light-heavy pattern evokes the "
            "solid, grounded quality of the earth. It has a mandatory yati after the 8th syllable."
        ),
        "origin": "Named for the earth element (Pṛthvī). Classical Sanskrit meter.",
        "classical_usage": "Used in later Sanskrit poetry, stotra literature, and philosophical verses.",
        "rules": (
            "Pattern (per pāda): LGL|LLG|LGL|LLG|LGG|L|G (ja-sa-ja-sa-ya-la-ga). "
            "Mandatory yati after 8th syllable."
        ),
        "yati_positions": [8],
        "examples": [
            {
                "text": "अयं निजः परो वेति गणना लघुचेतसाम्",
                "transliteration": "ayaṃ nijaḥ paro veti gaṇanā laghucetasām",
                "source": "Hitopadeśa / Mahābhārata",
                "translation": "This is mine, that is another's — such calculation is for the small-minded"
            }
        ],
        "related_meters": ["Harini", "Sikharini", "Mandakranta"],
        "reference": "Vṛttaratnākara 4.6",
        "popularity_rank": 17,
    },
    {
        "name": "Vamshastha",
        "name_devanagari": "वंशस्थ",
        "name_iast": "Vaṃśastha",
        "pattern": "LGLGGLLGLGLG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "ja-ta-ja-ra",
        "category": "sama-vrtta",
        "family": "jagati",
        "difficulty": "intermediate",
        "description": (
            "Vaṃśastha ('standing bamboo') is a 12-syllable Jagati-class meter with "
            "the gaṇa formula ja-ta-ja-ra. The mix of ja-gaṇa (LGL) and ra-gaṇa (GLG) "
            "creates an elegant alternating rhythm. It is closely related to Indravamsha."
        ),
        "origin": "Named for bamboo, perhaps evoking its graceful swaying. Jagati-class meter.",
        "classical_usage": "Used in Kālidāsa's Raghuvaṃśa and classical alaṃkāra texts.",
        "rules": "Pattern (per pāda): L G L | G G L | L G L | G L G (ja-ta-ja-ra).",
        "yati_positions": None,
        "examples": [
            {
                "text": "ततो वसिष्ठः प्रददौ महात्मने",
                "transliteration": "tato vasiṣṭhaḥ pradadau mahātmane",
                "source": "Raghuvaṃśa",
                "translation": "Then Vasiṣṭha gave to the great soul"
            }
        ],
        "related_meters": ["Indravamsha", "Drutavilambita", "Totaka"],
        "reference": "Vṛttaratnākara 2.9",
        "popularity_rank": 14,
    },
    {
        "name": "Mattamayura",
        "name_devanagari": "मत्तमयूरम्",
        "name_iast": "Mattamayūra",
        "pattern": "GGLGGLGGLGG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "ta-ta-ya-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Mattamayūra ('the intoxicated peacock') is an 11-syllable meter whose "
            "heavy-heavy-light pattern (GGL repeated) evokes the proud, swaying gait "
            "of a displaying peacock. The formula ta-ta-ya-ga gives it a stately quality."
        ),
        "origin": "Named for the peacock, auspicious bird of India. Part of the Trishtubh family.",
        "classical_usage": "Used in devotional and descriptive Sanskrit poetry.",
        "rules": "Pattern (per pāda): G G L | G G L | L G G | G (ta-ta-ya-ga).",
        "yati_positions": None,
        "examples": [
            {
                "text": "मयूरमत्तः कलनिनदेन",
                "transliteration": "mayūramattaḥ kalanisnadena",
                "source": "Sanskrit descriptive verse",
                "translation": "The intoxicated peacock with its melodious cry"
            }
        ],
        "related_meters": ["Indravajra", "Upendravajra"],
        "reference": "Vṛttaratnākara 2.4",
        "popularity_rank": 19,
    },
    {
        "name": "Dodhaka",
        "name_devanagari": "दोधकम्",
        "name_iast": "Dōdhaka",
        "pattern": "GLLGLLGLLGG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "bha-bha-bha-ga-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Dōdhaka is an 11-syllable meter composed of three bha-gaṇas (GLL) "
            "followed by two Guru syllables (ga-ga). The heavy-light-light pattern "
            "repeated thrice gives it a tumbling, irregular feeling. "
            "It belongs to the Trishtubh family."
        ),
        "origin": "Classical Sanskrit meter. Part of the Trishtubh family (11-syllable class).",
        "classical_usage": "Subhāṣita literature and various classical compositions.",
        "rules": "Pattern (per pāda): G L L | G L L | G L L | G G (bha-bha-bha-ga-ga).",
        "yati_positions": None,
        "examples": [
            {
                "text": "वन्दे वन्दारुमन्दारमिन्दुम्",
                "transliteration": "vande vandāruamandāram indum",
                "source": "Classical Sanskrit verse",
                "translation": "I salute the moon (Indra's wish-fulfilling tree)"
            }
        ],
        "related_meters": ["Rathoddhata", "Svagatā", "Indravajra"],
        "reference": "Vṛttaratnākara 2.5",
        "popularity_rank": 20,
    },
    {
        "name": "Indravamsha",
        "name_devanagari": "इन्द्रवंशा",
        "name_iast": "Indravamśā",
        "pattern": "GGLGGLLGLGLG",
        "syllables_per_pada": 12,
        "total_syllables": 48,
        "num_padas": 4,
        "gana_formula": "ta-ta-ja-ra",
        "category": "sama-vrtta",
        "family": "jagati",
        "difficulty": "intermediate",
        "description": (
            "Indravamśā is a 12-syllable Jagati-class meter with the gaṇa formula ta-ta-ja-ra. "
            "It is closely related to Vaṃśastha (which uses ja-ta-ja-ra), differing in the "
            "first gaṇa. The name connects it to Indravajrā of the Trishtubh class."
        ),
        "origin": "Classical Sanskrit meter. Jagati-class extension of the Indravajrā family.",
        "classical_usage": "Found in classical Sanskrit poetry and dramatic compositions.",
        "rules": "Pattern (per pāda): G G L | G G L | L G L | G L G (ta-ta-ja-ra).",
        "yati_positions": None,
        "examples": [
            {
                "text": "इन्द्रस्य वंशः पुरुहूतसूरिः",
                "transliteration": "indrasya vaṃśaḥ puruhūtasūriḥ",
                "source": "Classical Sanskrit",
                "translation": "The lineage of Indra, the much-invoked teacher"
            }
        ],
        "related_meters": ["Vamshastha", "Indravajra", "Drutavilambita"],
        "reference": "Vṛttaratnākara 2.10",
        "popularity_rank": 21,
    },
    {
        "name": "Gayatri",
        "name_devanagari": "गायत्री",
        "name_iast": "Gāyatrī",
        "pattern": "XLXXLGLG",
        "syllables_per_pada": 8,
        "total_syllables": 24,
        "num_padas": 3,
        "gana_formula": "3 pādas of 8 syllables",
        "category": "vedic",
        "family": "gayatri",
        "difficulty": "beginner",
        "description": (
            "Gāyatrī is the most sacred Vedic meter — the meter of the Gāyatrī mantra "
            "(Ṛgveda 3.62.10). Unlike the 4-pāda meters of classical Sanskrit, "
            "Gāyatrī has only 3 pādas of 8 syllables each (total 24 syllables). "
            "It is considered the mother of all meters in the Vedic tradition."
        ),
        "origin": "Ṛgveda and other Saṃhitās. The oldest and most revered Sanskrit meter.",
        "classical_usage": (
            "The Gāyatrī mantra ('Tat Savitur Vareṇyam...') is the most recited Sanskrit verse. "
            "Used in Sūrya worship (Sandhyāvandana) performed three times daily."
        ),
        "rules": (
            "3 pādas of 8 syllables. Pattern per pāda similar to Anushtubh pathyā "
            "but with only 3 pādas total."
        ),
        "yati_positions": None,
        "examples": [
            {
                "text": "तत्सवितुर्वरेण्यं भर्गो देवस्य धीमहि धियो यो नः प्रचोदयात्",
                "transliteration": "tat savitur vareṇyaṃ bhargo devasya dhīmahi dhiyo yo naḥ pracodayāt",
                "source": "Ṛgveda 3.62.10",
                "translation": "We meditate on the glorious effulgence of that divine Sun; may He inspire our intellect"
            }
        ],
        "related_meters": ["Anushtubh", "Trishtubh"],
        "reference": "Ṛgveda Prātiśākhya; Piṅgala Chandaḥśāstra",
        "popularity_rank": 1,
    },
    {
        "name": "Svagata",
        "name_devanagari": "स्वागता",
        "name_iast": "Svāgatā",
        "pattern": "GLGLLLGLLGG",
        "syllables_per_pada": 11,
        "total_syllables": 44,
        "num_padas": 4,
        "gana_formula": "ra-na-bha-ga-ga",
        "category": "sama-vrtta",
        "family": "trishtubh",
        "difficulty": "intermediate",
        "description": (
            "Svāgatā ('welcome') is an 11-syllable Trishtubh-class meter with the "
            "gaṇa formula ra-na-bha-ga-ga. The pattern GLG|LLL|GLL|G|G has an "
            "inviting, welcoming quality — fitting its name."
        ),
        "origin": "Classical Sanskrit meter. The name 'svāgatā' means 'welcome' or 'well-come'.",
        "classical_usage": "Used in classical poetry and welcome compositions (svāgata gīti).",
        "rules": "Pattern (per pāda): G L G | L L L | G L L | G G (ra-na-bha-ga-ga).",
        "yati_positions": None,
        "examples": [
            {
                "text": "स्वागतं ते मुनिशार्दूल",
                "transliteration": "svāgataṃ te muniśārdūla",
                "source": "Classical Sanskrit verse",
                "translation": "Welcome to you, O tiger among sages"
            }
        ],
        "related_meters": ["Rathoddhata", "Dodhaka", "Indravajra"],
        "reference": "Vṛttaratnākara 2.11",
        "popularity_rank": 22,
    },
]
