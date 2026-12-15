/* Kannada Dictionary — client-side search.
   Data is split by first letter and loaded on demand.
   MANIFEST and COMMON are embedded by the build script. */
(function () {
  'use strict';
  var MANIFEST = {"types": ["noun", "independent clause", "preposition", "interjection", "verb", "adjective", "adverb", "conjunction", "", "sentence", "pronoun", "suffix", "prepositional phrase", "pr.p.", "prefix", "ವ.", "v+c32968.", "v.."], "totalWords": 151280, "heads": {"ಅ": 0, "ಆ": 1, "ಉ": 2, "ಕ": 3, "ಗ": 4, "ಚ": 5, "ಜ": 6, "ತ": 7, "ದ": 8, "ನ": 9, "ಪ": 10, "ಬ": 11, "ಮ": 12, "ವ": 13, "ಸ": 14, "ಹ": 15, "ಇ": 16, "ಈ": 16, "ಊ": 16, "ಋ": 16, "ಎ": 16, "ಏ": 16, "ಐ": 16, "ಒ": 16, "ಓ": 16, "ಔ": 16, "ಖ": 16, "ಘ": 16, "ಙ": 16, "ಛ": 16, "ಝ": 16, "ಞ": 16, "ಟ": 16, "ಠ": 16, "ಡ": 16, "ಢ": 16, "ಣ": 16, "ಥ": 16, "ಧ": 16, "ಫ": 16, "ಭ": 16, "ಯ": 17, "ರ": 17, "ಱ": 17, "ಲ": 17, "ಶ": 17, "ಷ": 17, "ಳ": 17, "ೞ": 17, "1": 17}, "files": [{"file": "kn-ಅ.json", "heads": ["ಅ"], "words": 13921, "bytes": 2086314}, {"file": "kn-ಆ.json", "heads": ["ಆ"], "words": 3688, "bytes": 563390}, {"file": "kn-ಉ.json", "heads": ["ಉ"], "words": 3856, "bytes": 599180}, {"file": "kn-ಕ.json", "heads": ["ಕ"], "words": 20570, "bytes": 3008143}, {"file": "kn-ಗ.json", "heads": ["ಗ"], "words": 6595, "bytes": 985507}, {"file": "kn-ಚ.json", "heads": ["ಚ"], "words": 4192, "bytes": 598611}, {"file": "kn-ಜ.json", "heads": ["ಜ"], "words": 3446, "bytes": 505050}, {"file": "kn-ತ.json", "heads": ["ತ"], "words": 7370, "bytes": 1077004}, {"file": "kn-ದ.json", "heads": ["ದ"], "words": 4760, "bytes": 685840}, {"file": "kn-ನ.json", "heads": ["ನ"], "words": 8382, "bytes": 1171176}, {"file": "kn-ಪ.json", "heads": ["ಪ"], "words": 11785, "bytes": 1872260}, {"file": "kn-ಬ.json", "heads": ["ಬ"], "words": 7720, "bytes": 1050110}, {"file": "kn-ಮ.json", "heads": ["ಮ"], "words": 10276, "bytes": 1491319}, {"file": "kn-ವ.json", "heads": ["ವ"], "words": 5444, "bytes": 897673}, {"file": "kn-ಸ.json", "heads": ["ಸ"], "words": 10442, "bytes": 1573342}, {"file": "kn-ಹ.json", "heads": ["ಹ"], "words": 6908, "bytes": 924928}, {"file": "kn-misc-17.json", "heads": ["ಇ", "ಈ", "ಊ", "ಋ", "ಎ", "ಏ", "ಐ", "ಒ", "ಓ", "ಔ", "ಖ", "ಘ", "ಙ", "ಛ", "ಝ", "ಞ", "ಟ", "ಠ", "ಡ", "ಢ", "ಣ", "ಥ", "ಧ", "ಫ", "ಭ"], "words": 14935, "bytes": 2141365}, {"file": "kn-misc-18.json", "heads": ["ಯ", "ರ", "ಱ", "ಲ", "ಶ", "ಷ", "ಳ", "ೞ", "1"], "words": 6990, "bytes": 1012766}], "headCounts": {"ಅ": 13921, "ಆ": 3688, "1": 1, "ಇ": 2049, "ಈ": 335, "ಉ": 3856, "ಊ": 405, "ಋ": 145, "ಎ": 2158, "ಏ": 707, "ಐ": 222, "ಒ": 2256, "ಓ": 473, "ಔ": 123, "ಕ": 20570, "ನ": 8382, "ಖ": 897, "ಗ": 6595, "ಘ": 488, "ಙ": 3, "ಚ": 4192, "ಛ": 266, "ಜ": 3446, "ಝ": 214, "ಞ": 2, "ಟ": 325, "ಠ": 147, "ಡ": 607, "ಢ": 88, "ಣ": 6, "ತ": 7370, "ಥ": 82, "ದ": 4760, "ಧ": 977, "ಪ": 11785, "ಫ": 334, "ಬ": 7720, "ಭ": 1626, "ಮ": 10276, "ವ": 5444, "ಯ": 647, "ರ": 2221, "ಲ": 1416, "ಶ": 2449, "ಷ": 174, "ಸ": 10442, "ಹ": 6908, "ಳ": 8, "ಱ": 69, "ೞ": 5}};
  var COMMON = [{"kn": "ನಮಸ್ಕಾರ", "en": "hello", "slug": "namaskara", "cat": "greetings"}, {"kn": "ಧನ್ಯವಾದ", "en": "thank you", "slug": "dhanya-vada", "cat": "greetings"}, {"kn": "ಸ್ವಾಗತ", "en": "welcome", "slug": "svagata", "cat": "greetings"}, {"kn": "ವಿದಾಯ", "en": "goodbye", "slug": "vidaya", "cat": "greetings"}, {"kn": "ನಮಸ್ತೆ", "en": "hello", "slug": "namaste", "cat": "greetings"}, {"kn": "ಬೀಳ್ಕೊಡುಗೆ", "en": "farewell", "slug": "bilkoduge", "cat": "greetings"}, {"kn": "ಕ್ಷಮೆ", "en": "forgiveness", "slug": "ksame", "cat": "greetings"}, {"kn": "ದಯವಿಟ್ಟು", "en": "please", "slug": "please", "cat": "greetings"}, {"kn": "ಹೌದು", "en": "yes", "slug": "haudi", "cat": "greetings"}, {"kn": "ಇಲ್ಲ", "en": "no", "slug": "illa", "cat": "greetings"}, {"kn": "ಶುಭಾಶಯ", "en": "best wishes", "slug": "subhasaya", "cat": "greetings"}, {"kn": "ಕ್ಷೇಮ", "en": "well-being", "slug": "ksema", "cat": "greetings"}, {"kn": "ಸುಪ್ರಭಾತ", "en": "good morning", "slug": "suprabhata", "cat": "greetings"}, {"kn": "ಅಮ್ಮ", "en": "mother", "slug": "amma", "cat": "family"}, {"kn": "ಅಪ್ಪ", "en": "father", "slug": "appa", "cat": "family"}, {"kn": "ಅಣ್ಣ", "en": "elder brother", "slug": "anna", "cat": "family"}, {"kn": "ತಮ್ಮ", "en": "younger brother", "slug": "tamma", "cat": "family"}, {"kn": "ಅಕ್ಕ", "en": "elder sister", "slug": "akka", "cat": "family"}, {"kn": "ತಂಗಿ", "en": "younger sister", "slug": "tangi", "cat": "family"}, {"kn": "ಮಗ", "en": "son", "slug": "maga", "cat": "family"}, {"kn": "ಮಗಳು", "en": "daughter", "slug": "magalu", "cat": "family"}, {"kn": "ಅಜ್ಜ", "en": "grandfather", "slug": "ajja", "cat": "family"}, {"kn": "ಅಜ್ಜಿ", "en": "grandmother", "slug": "ajji", "cat": "family"}, {"kn": "ಗಂಡ", "en": "husband", "slug": "ganda", "cat": "family"}, {"kn": "ಹೆಂಡತಿ", "en": "wife", "slug": "hendati", "cat": "family"}, {"kn": "ಮಗು", "en": "child", "slug": "magu", "cat": "family"}, {"kn": "ಕುಟುಂಬ", "en": "family", "slug": "kutumba", "cat": "family"}, {"kn": "ಸ್ನೇಹಿತ", "en": "friend", "slug": "snehita", "cat": "family"}, {"kn": "ಅನ್ನ", "en": "rice", "slug": "anna-2", "cat": "food"}, {"kn": "ನೀರು", "en": "water", "slug": "niru", "cat": "food"}, {"kn": "ಹಾಲು", "en": "milk", "slug": "halu", "cat": "food"}, {"kn": "ರೊಟ್ಟಿ", "en": "bread", "slug": "rotti", "cat": "food"}, {"kn": "ಹಣ್ಣು", "en": "fruit", "slug": "hannu", "cat": "food"}, {"kn": "ತರಕಾರಿ", "en": "vegetable", "slug": "tarakari", "cat": "food"}, {"kn": "ಮಾಂಸ", "en": "meat", "slug": "mamsa", "cat": "food"}, {"kn": "ಮೀನು", "en": "fish", "slug": "minu", "cat": "food"}, {"kn": "ಮೊಟ್ಟೆ", "en": "egg", "slug": "motte", "cat": "food"}, {"kn": "ಸಕ್ಕರೆ", "en": "sugar", "slug": "sakkare", "cat": "food"}, {"kn": "ಉಪ್ಪು", "en": "salt", "slug": "uppu", "cat": "food"}, {"kn": "ಚಹಾ", "en": "tea", "slug": "caha", "cat": "food"}, {"kn": "ಕಾಫಿ", "en": "coffee", "slug": "kaphi", "cat": "food"}, {"kn": "ಬೆಣ್ಣೆ", "en": "butter", "slug": "benne", "cat": "food"}, {"kn": "ಮೊಸರು", "en": "curd", "slug": "mosaru", "cat": "food"}, {"kn": "ಊಟ", "en": "meal", "slug": "uta", "cat": "food"}, {"kn": "ಕಣ್ಣು", "en": "eye", "slug": "kannu", "cat": "body"}, {"kn": "ಕಿವಿ", "en": "ear", "slug": "kivi", "cat": "body"}, {"kn": "ಮೂಗು", "en": "nose", "slug": "mugu", "cat": "body"}, {"kn": "ಬಾಯಿ", "en": "mouth", "slug": "bayi", "cat": "body"}, {"kn": "ಕೈ", "en": "hand", "slug": "kai", "cat": "body"}, {"kn": "ಕಾಲು", "en": "leg", "slug": "kalu", "cat": "body"}, {"kn": "ತಲೆ", "en": "head", "slug": "tale", "cat": "body"}, {"kn": "ಹೃದಯ", "en": "heart", "slug": "hrdaya", "cat": "body"}, {"kn": "ಹಲ್ಲು", "en": "tooth", "slug": "hallu", "cat": "body"}, {"kn": "ಕೂದಲು", "en": "hair", "slug": "kudalu", "cat": "body"}, {"kn": "ಬೆರಳು", "en": "finger", "slug": "beralu", "cat": "body"}, {"kn": "ಚರ್ಮ", "en": "skin", "slug": "carma", "cat": "body"}, {"kn": "ಸೂರ್ಯ", "en": "sun", "slug": "surya", "cat": "nature"}, {"kn": "ಚಂದ್ರ", "en": "moon", "slug": "candra", "cat": "nature"}, {"kn": "ನಕ್ಷತ್ರ", "en": "star", "slug": "naksatra", "cat": "nature"}, {"kn": "ಮಳೆ", "en": "rain", "slug": "male", "cat": "nature"}, {"kn": "ಮೋಡ", "en": "cloud", "slug": "moda", "cat": "nature"}, {"kn": "ಗಾಳಿ", "en": "wind", "slug": "gali", "cat": "nature"}, {"kn": "ಬೆಂಕಿ", "en": "fire", "slug": "benki", "cat": "nature"}, {"kn": "ಭೂಮಿ", "en": "earth", "slug": "bhumi", "cat": "nature"}, {"kn": "ಆಕಾಶ", "en": "sky", "slug": "akasa", "cat": "nature"}, {"kn": "ಸಮುದ್ರ", "en": "sea", "slug": "samudra", "cat": "nature"}, {"kn": "ನದಿ", "en": "river", "slug": "nadi", "cat": "nature"}, {"kn": "ಪರ್ವತ", "en": "mountain", "slug": "parvata", "cat": "nature"}, {"kn": "ಮರ", "en": "tree", "slug": "mara", "cat": "nature"}, {"kn": "ಹೂವು", "en": "flower", "slug": "huvu", "cat": "nature"}, {"kn": "ಮನೆ", "en": "house", "slug": "mane", "cat": "home"}, {"kn": "ಬಾಗಿಲು", "en": "door", "slug": "bagilu", "cat": "home"}, {"kn": "ಕಿಟಕಿ", "en": "window", "slug": "kitaki", "cat": "home"}, {"kn": "ಮೇಜು", "en": "table", "slug": "meju", "cat": "home"}, {"kn": "ಕುರ್ಚಿ", "en": "chair", "slug": "kurci", "cat": "home"}, {"kn": "ಹಾಸಿಗೆ", "en": "bed", "slug": "hasige", "cat": "home"}, {"kn": "ಪಾಕಶಾಲೆ", "en": "kitchen", "slug": "paka-sale", "cat": "home"}, {"kn": "ಪುಸ್ತಕ", "en": "book", "slug": "pustaka", "cat": "home"}, {"kn": "ದೀಪ", "en": "lamp", "slug": "dipa", "cat": "home"}, {"kn": "ಕನ್ನಡಿ", "en": "mirror", "slug": "kannadi", "cat": "home"}, {"kn": "ಗಡಿಯಾರ", "en": "clock", "slug": "gadiyara", "cat": "home"}, {"kn": "ಕೀಲಿ", "en": "key", "slug": "kili", "cat": "home"}, {"kn": "ಹೋಗು", "en": "go", "slug": "hogu", "cat": "verbs"}, {"kn": "ಬರು", "en": "come", "slug": "baru", "cat": "verbs"}, {"kn": "ತಿನ್ನು", "en": "eat", "slug": "tinnu", "cat": "verbs"}, {"kn": "ಕುಡಿ", "en": "drink", "slug": "kudi", "cat": "verbs"}, {"kn": "ಓದು", "en": "read", "slug": "odu", "cat": "verbs"}, {"kn": "ಬರೆ", "en": "write", "slug": "bare", "cat": "verbs"}, {"kn": "ನೋಡು", "en": "see", "slug": "nodu", "cat": "verbs"}, {"kn": "ಕೇಳು", "en": "listen", "slug": "kelu", "cat": "verbs"}, {"kn": "ಮಾತಾಡು", "en": "speak", "slug": "matadu", "cat": "verbs"}, {"kn": "ನಡೆ", "en": "walk", "slug": "nade", "cat": "verbs"}, {"kn": "ಓಡು", "en": "run", "slug": "odu-2", "cat": "verbs"}, {"kn": "ಮಲಗು", "en": "sleep", "slug": "malagu", "cat": "verbs"}, {"kn": "ಏಳು", "en": "wake up", "slug": "elu", "cat": "verbs"}, {"kn": "ಮಾಡು", "en": "do", "slug": "madu", "cat": "verbs"}, {"kn": "ಒಂದು", "en": "one", "slug": "ondu", "cat": "numbers"}, {"kn": "ಎರಡು", "en": "two", "slug": "eradu", "cat": "numbers"}, {"kn": "ಮೂರು", "en": "three", "slug": "muru", "cat": "numbers"}, {"kn": "ನಾಲ್ಕು", "en": "four", "slug": "nalku", "cat": "numbers"}, {"kn": "ಐದು", "en": "five", "slug": "aidu", "cat": "numbers"}, {"kn": "ಆರು", "en": "six", "slug": "aru", "cat": "numbers"}, {"kn": "ಏಳು", "en": "seven", "slug": "elu-2", "cat": "numbers"}, {"kn": "ಎಂಟು", "en": "eight", "slug": "entu", "cat": "numbers"}, {"kn": "ಒಂಬತ್ತು", "en": "nine", "slug": "ombattu", "cat": "numbers"}, {"kn": "ಹತ್ತು", "en": "ten", "slug": "hattu", "cat": "numbers"}, {"kn": "ನೂರು", "en": "hundred", "slug": "nuru", "cat": "numbers"}, {"kn": "ಸಾವಿರ", "en": "thousand", "slug": "savira", "cat": "numbers"}, {"kn": "ದಿನ", "en": "day", "slug": "dina", "cat": "time"}, {"kn": "ರಾತ್ರಿ", "en": "night", "slug": "ratri", "cat": "time"}, {"kn": "ಬೆಳಿಗ್ಗೆ", "en": "morning", "slug": "beligge", "cat": "time"}, {"kn": "ಸಂಜೆ", "en": "evening", "slug": "sanje", "cat": "time"}, {"kn": "ವಾರ", "en": "week", "slug": "vara", "cat": "time"}, {"kn": "ತಿಂಗಳು", "en": "month", "slug": "tingalu", "cat": "time"}, {"kn": "ವರ್ಷ", "en": "year", "slug": "varsa", "cat": "time"}, {"kn": "ಇಂದು", "en": "today", "slug": "indu", "cat": "time"}, {"kn": "ನಾಳೆ", "en": "tomorrow", "slug": "nale", "cat": "time"}, {"kn": "ನಿನ್ನೆ", "en": "yesterday", "slug": "ninne", "cat": "time"}, {"kn": "ಈಗ", "en": "now", "slug": "iga", "cat": "time"}, {"kn": "ಸಮಯ", "en": "time", "slug": "samaya", "cat": "time"}, {"kn": "ಪ್ರೀತಿ", "en": "love", "slug": "priti", "cat": "feelings"}, {"kn": "ಸಂತೋಷ", "en": "happiness", "slug": "santosa", "cat": "feelings"}, {"kn": "ದುಃಖ", "en": "sorrow", "slug": "duhkha", "cat": "feelings"}, {"kn": "ಸ್ನೇಹ", "en": "friendship", "slug": "sneha", "cat": "feelings"}, {"kn": "ಶಾಂತಿ", "en": "peace", "slug": "santi", "cat": "feelings"}, {"kn": "ನಗು", "en": "smile", "slug": "nagu", "cat": "feelings"}, {"kn": "ಸುಂದರ", "en": "beautiful", "slug": "sundara", "cat": "qualities"}, {"kn": "ಸತ್ಯ", "en": "truth", "slug": "satya", "cat": "qualities"}, {"kn": "ಒಳ್ಳೆ", "en": "good", "slug": "olle", "cat": "qualities"}, {"kn": "ಕೆಟ್ಟ", "en": "bad", "slug": "ketta", "cat": "qualities"}, {"kn": "ಜೀವನ", "en": "life", "slug": "jivana", "cat": "everyday"}, {"kn": "ಹಣ", "en": "money", "slug": "hana", "cat": "everyday"}, {"kn": "ಕೆಲಸ", "en": "work", "slug": "kelasa", "cat": "everyday"}, {"kn": "ಶಾಲೆ", "en": "school", "slug": "sale", "cat": "everyday"}, {"kn": "ಆರೋಗ್ಯ", "en": "health", "slug": "arogya", "cat": "everyday"}, {"kn": "ಕನಸು", "en": "dream", "slug": "kanasu", "cat": "everyday"}, {"kn": "ಬೆಳಕು", "en": "light", "slug": "belaku", "cat": "nature"}, {"kn": "ಕತ್ತಲು", "en": "darkness", "slug": "kattalu", "cat": "nature"}, {"kn": "ಲೋಕ", "en": "world", "slug": "loka", "cat": "nature"}, {"kn": "ವಿದ್ಯಾರ್ಥಿ", "en": "student", "slug": "vidyarthi", "cat": "education"}, {"kn": "ಶಿಕ್ಷಕ", "en": "teacher", "slug": "siksaka", "cat": "education"}, {"kn": "ಪರೀಕ್ಷೆ", "en": "examination", "slug": "parikse", "cat": "education"}, {"kn": "ಪಾಠ", "en": "lesson", "slug": "patha", "cat": "education"}, {"kn": "ಪ್ರಶ್ನೆ", "en": "question", "slug": "prasne", "cat": "education"}, {"kn": "ಉತ್ತರ", "en": "answer", "slug": "uttara", "cat": "education"}, {"kn": "ಜ್ಞಾನ", "en": "knowledge", "slug": "jnana", "cat": "education"}, {"kn": "ಭಾಷೆ", "en": "language", "slug": "bhase", "cat": "education"}, {"kn": "ಪದ", "en": "word", "slug": "pada", "cat": "education"}, {"kn": "ವಾಕ್ಯ", "en": "sentence", "slug": "vakya", "cat": "education"}, {"kn": "ಕಥೆ", "en": "story", "slug": "kathe", "cat": "education"}, {"kn": "ಕವಿತೆ", "en": "poem", "slug": "kavite", "cat": "education"}, {"kn": "ಗಣಿತ", "en": "mathematics", "slug": "ganita", "cat": "education"}, {"kn": "ವಿಜ್ಞಾನ", "en": "science", "slug": "vijnana", "cat": "education"}, {"kn": "ಇತಿಹಾಸ", "en": "history", "slug": "itihasa", "cat": "education"}, {"kn": "ವೈದ್ಯ", "en": "doctor", "slug": "vaidya", "cat": "health"}, {"kn": "ಆಸ್ಪತ್ರೆ", "en": "hospital", "slug": "aspatre", "cat": "health"}, {"kn": "ಔಷಧ", "en": "medicine", "slug": "ausadha", "cat": "health"}, {"kn": "ಜ್ವರ", "en": "fever", "slug": "jvara", "cat": "health"}, {"kn": "ನೋವು", "en": "pain", "slug": "novu", "cat": "health"}, {"kn": "ರೋಗ", "en": "disease", "slug": "roga", "cat": "health"}, {"kn": "ರಕ್ತ", "en": "blood", "slug": "rakta", "cat": "health"}, {"kn": "ಮೂಳೆ", "en": "bone", "slug": "mule", "cat": "health"}, {"kn": "ಚಿಕಿತ್ಸೆ", "en": "treatment", "slug": "cikitse", "cat": "health"}, {"kn": "ಶಕ್ತಿ", "en": "strength", "slug": "sakti", "cat": "health"}, {"kn": "ನಿದ್ದೆ", "en": "sleep", "slug": "nidde", "cat": "health"}, {"kn": "ಹಸಿವು", "en": "hunger", "slug": "hasivu", "cat": "health"}, {"kn": "ಬಾಯಾರಿಕೆ", "en": "thirst", "slug": "bayarike", "cat": "health"}, {"kn": "ಗಾಯ", "en": "wound", "slug": "gaya", "cat": "health"}, {"kn": "ಕೆಮ್ಮು", "en": "cough", "slug": "kemmu", "cat": "health"}, {"kn": "ರಸ್ತೆ", "en": "road", "slug": "raste", "cat": "travel"}, {"kn": "ರೈಲು", "en": "train", "slug": "railu", "cat": "travel"}, {"kn": "ವಿಮಾನ", "en": "airplane", "slug": "vimana", "cat": "travel"}, {"kn": "ನಗರ", "en": "city", "slug": "nagara", "cat": "travel"}, {"kn": "ಹಳ್ಳಿ", "en": "village", "slug": "halli", "cat": "travel"}, {"kn": "ಮಾರುಕಟ್ಟೆ", "en": "market", "slug": "marukatte", "cat": "travel"}, {"kn": "ಅಂಗಡಿ", "en": "shop", "slug": "angadi", "cat": "travel"}, {"kn": "ಬೆಲೆ", "en": "price", "slug": "bele", "cat": "travel"}, {"kn": "ಪ್ರಯಾಣ", "en": "journey", "slug": "prayana", "cat": "travel"}, {"kn": "ಸೇತುವೆ", "en": "bridge", "slug": "setuve", "cat": "travel"}, {"kn": "ನಿಲ್ದಾಣ", "en": "station", "slug": "nildana", "cat": "travel"}, {"kn": "ದಿಕ್ಕು", "en": "direction", "slug": "dikku", "cat": "travel"}, {"kn": "ದಕ್ಷಿಣ", "en": "south", "slug": "daksina", "cat": "travel"}, {"kn": "ಪೂರ್ವ", "en": "east", "slug": "purva", "cat": "travel"}, {"kn": "ಪಶ್ಚಿಮ", "en": "west", "slug": "pascima", "cat": "travel"}, {"kn": "ದೂರ", "en": "distance", "slug": "dura", "cat": "travel"}, {"kn": "ಹತ್ತಿರ", "en": "near", "slug": "hattira", "cat": "travel"}, {"kn": "ನಕ್ಷೆ", "en": "map", "slug": "nakse", "cat": "travel"}, {"kn": "ಕಚೇರಿ", "en": "office", "slug": "kaceri", "cat": "work"}, {"kn": "ಸಂಬಳ", "en": "salary", "slug": "sambala", "cat": "work"}, {"kn": "ಸಾಲ", "en": "loan", "slug": "sala", "cat": "work"}, {"kn": "ಬಡ್ಡಿ", "en": "interest", "slug": "baddi", "cat": "work"}, {"kn": "ಲಾಭ", "en": "profit", "slug": "labha", "cat": "work"}, {"kn": "ನಷ್ಟ", "en": "loss", "slug": "nasta", "cat": "work"}, {"kn": "ವ್ಯಾಪಾರ", "en": "business", "slug": "vyapara", "cat": "work"}, {"kn": "ರೈತ", "en": "farmer", "slug": "raita", "cat": "work"}, {"kn": "ಕಾರ್ಮಿಕ", "en": "worker", "slug": "karmika", "cat": "work"}, {"kn": "ಉದ್ಯೋಗ", "en": "job", "slug": "udyoga", "cat": "work"}, {"kn": "ತೆರಿಗೆ", "en": "tax", "slug": "terige", "cat": "work"}, {"kn": "ಬಾಡಿಗೆ", "en": "rent", "slug": "badige", "cat": "work"}, {"kn": "ಖರ್ಚು", "en": "expense", "slug": "kharcu", "cat": "work"}, {"kn": "ಉಳಿತಾಯ", "en": "savings", "slug": "ulitaya", "cat": "work"}, {"kn": "ಗ್ರಾಹಕ", "en": "customer", "slug": "grahaka", "cat": "work"}, {"kn": "ಬಟ್ಟೆ", "en": "cloth", "slug": "batte", "cat": "objects"}, {"kn": "ಅಂಗಿ", "en": "shirt", "slug": "angi", "cat": "objects"}, {"kn": "ಸೀರೆ", "en": "saree", "slug": "sire", "cat": "objects"}, {"kn": "ಚಪ್ಪಲಿ", "en": "slipper", "slug": "cappali", "cat": "objects"}, {"kn": "ಚೀಲ", "en": "bag", "slug": "cila", "cat": "objects"}, {"kn": "ಕಾಗದ", "en": "paper", "slug": "kagada", "cat": "objects"}, {"kn": "ಪಾತ್ರೆ", "en": "vessel", "slug": "patre", "cat": "objects"}, {"kn": "ಚಮಚ", "en": "spoon", "slug": "camaca", "cat": "objects"}, {"kn": "ತಟ್ಟೆ", "en": "plate", "slug": "tatte", "cat": "objects"}, {"kn": "ಲೋಟ", "en": "tumbler", "slug": "lota", "cat": "objects"}, {"kn": "ಕಂಬಳಿ", "en": "blanket", "slug": "kambali", "cat": "objects"}, {"kn": "ಸಾಬೂನು", "en": "soap", "slug": "sabunu", "cat": "objects"}, {"kn": "ನಾಯಿ", "en": "dog", "slug": "nayi", "cat": "animals"}, {"kn": "ಬೆಕ್ಕು", "en": "cat", "slug": "bekku", "cat": "animals"}, {"kn": "ಹಸು", "en": "cow", "slug": "hasu", "cat": "animals"}, {"kn": "ಕುದುರೆ", "en": "horse", "slug": "kudure", "cat": "animals"}, {"kn": "ಆನೆ", "en": "elephant", "slug": "ane", "cat": "animals"}, {"kn": "ಹುಲಿ", "en": "tiger", "slug": "huli", "cat": "animals"}, {"kn": "ಸಿಂಹ", "en": "lion", "slug": "simha", "cat": "animals"}, {"kn": "ಹಕ್ಕಿ", "en": "bird", "slug": "hakki", "cat": "animals"}, {"kn": "ಹಾವು", "en": "snake", "slug": "havu", "cat": "animals"}, {"kn": "ಕೋತಿ", "en": "monkey", "slug": "koti", "cat": "animals"}, {"kn": "ಭಯ", "en": "fear", "slug": "bhaya", "cat": "life"}, {"kn": "ಕೋಪ", "en": "anger", "slug": "kopa", "cat": "life"}, {"kn": "ಧೈರ್ಯ", "en": "courage", "slug": "dhairya", "cat": "life"}, {"kn": "ನಂಬಿಕೆ", "en": "trust", "slug": "nambike", "cat": "life"}, {"kn": "ಆಸೆ", "en": "desire", "slug": "ase", "cat": "life"}, {"kn": "ನೆನಪು", "en": "memory", "slug": "nenapu", "cat": "life"}, {"kn": "ಸುಖ", "en": "comfort", "slug": "sukha", "cat": "life"}, {"kn": "ಕಷ್ಟ", "en": "difficulty", "slug": "kasta", "cat": "life"}, {"kn": "ಸುಲಭ", "en": "easy", "slug": "sulabha", "cat": "life"}, {"kn": "ದೊಡ್ಡ", "en": "big", "slug": "dodda", "cat": "life"}, {"kn": "ಚಿಕ್ಕ", "en": "small", "slug": "cikka", "cat": "life"}, {"kn": "ಹೊಸ", "en": "new", "slug": "hosa", "cat": "life"}, {"kn": "ಹಳೆಯ", "en": "old", "slug": "haleya", "cat": "life"}, {"kn": "ವೇಗ", "en": "speed", "slug": "vega", "cat": "life"}, {"kn": "ಹಾಡು", "en": "song", "slug": "hadu", "cat": "life"}];
  var ORDER = 'ಅಆಇಈಉಊಋಎಏಐಒಓಔಕಖಗಘಙಚಛಜಝಞಟಠಡಢಣತಥದಧನಪಫಬಭಮಯರಱಲವಶಷಸಹಳೞ'.split('');
  var DATA = 'data/';
  var cache = {};          // fileIdx -> words array
  var phoneCache = null;   // {p:[], r:[]}
  var reverseCache = {};   // 'am' | 'nz' -> {keyword: [[fi,wi],...]}
  var pending = {};        // fileIdx -> promise

  var $ = function (id) { return document.getElementById(id); };

  function esc(s) {
    return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function isKannada(s) { return /[\u0C80-\u0CFF]/.test(s); }
  // Fold scholarly romanization to plain ASCII: nīru -> niru, taŋgi -> tangi.
  function fold(s) {
    return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '')
      .replace(/ŋ/g, 'n').replace(/ř/g, 'r').replace(/ł/g, 'l');
  }
  // Common romanized spellings use doubled vowels (neeru, bhoomi) while the
  // dictionary uses macrons (nīru, bhūmi). Try the variants: ee->i, aa->a,
  // oo->u and oo->o, so "neeru" finds "nīru".
  function variants(q) {
    var subs = [['ee', 'i'], ['aa', 'a'], ['oo', 'u'], ['oo', 'o']];
    var out = [q];
    subs.forEach(function (s) {
      out.slice().forEach(function (v) {
        if (v.indexOf(s[0]) !== -1) {
          var nv = v.split(s[0]).join(s[1]);
          if (out.indexOf(nv) === -1) out.push(nv);
        }
      });
    });
    return out.slice(0, 8);
  }
  function posLabel(t) {
    return (typeof t === 'number') ? (MANIFEST.types[t] || '') : String(t);
  }
  function commonSlug(kn) {
    for (var i = 0; i < COMMON.length; i++) if (COMMON[i].kn === kn) return COMMON[i].slug;
    return null;
  }

  function loadFile(fi) {
    if (cache[fi]) return Promise.resolve(cache[fi]);
    if (pending[fi]) return pending[fi];
    pending[fi] = fetch(DATA + MANIFEST.files[fi].file).then(function (r) {
      if (!r.ok) throw new Error('load failed');
      return r.json();
    }).then(function (words) { cache[fi] = words; return words; });
    return pending[fi];
  }
  function loadPhone() {
    if (phoneCache) return Promise.resolve(phoneCache);
    return fetch(DATA + 'phone.json').then(function (r) { return r.json(); })
      .then(function (j) { phoneCache = j; return j; });
  }
  function loadReverse(lq) {
    var half = lq.charAt(0) <= 'm' ? 'am' : 'nz';
    if (reverseCache[half]) return Promise.resolve(reverseCache[half]);
    return fetch(DATA + 'reverse-' + half + '.json').then(function (r) { return r.json(); })
      .then(function (j) { reverseCache[half] = j; return j; });
  }
  // resolve [[fileIdx, wordIdx], ...] -> [{w, phone, defs, fi, wi}]
  function resolveRefs(refs) {
    var byFile = {};
    refs.forEach(function (ref) {
      (byFile[ref[0]] = byFile[ref[0]] || []).push(ref[1]);
    });
    var jobs = Object.keys(byFile).map(function (fi) {
      return loadFile(+fi).then(function (words) {
        return byFile[fi].map(function (wi) {
          var e = words[wi];
          return e ? { w: e[0], phone: e[1], defs: e[2], fi: +fi, wi: wi } : null;
        }).filter(Boolean);
      });
    });
    return Promise.all(jobs).then(function (groups) {
      var out = [];
      groups.forEach(function (g) { out = out.concat(g); });
      return out;
    });
  }
  function defsHtml(defs, max) {
    var n = Math.min(defs.length, max || 2);
    var h = '';
    for (var i = 0; i < n; i++) {
      h += '<p class="r-def"><span class="pos">' + esc(posLabel(defs[i][0])) + '</span>' +
        esc(defs[i][1]) + '</p>';
    }
    if (defs.length > n) h += '<p class="r-more">+' + (defs.length - n) + ' ಇನ್ನಷ್ಟು ಅರ್ಥಗಳು</p>';
    return h;
  }
  function resultHtml(e) {
    var slug = commonSlug(e.w);
    var word = slug
      ? '<a href="words/' + slug + '.html">' + esc(e.w) + '</a>'
      : esc(e.w);
    return '<div class="result"><div><span class="r-word">' + word + '</span>' +
      (e.phone ? '<span class="r-phone">' + esc(e.phone) + '</span>' : '') + '</div>' +
      defsHtml(e.defs, 2) + '</div>';
  }
  function renderGroups(groups) {
    var box = $('results');
    if (!box) return;
    var h = '';
    groups.forEach(function (g) {
      if (!g.items.length) return;
      h += '<div class="result-group"><h3>' + esc(g.title) + '</h3>' +
        g.items.map(resultHtml).join('') + '</div>';
    });
    box.innerHTML = h || '<p class="muted">ಯಾವುದೂ ಸಿಗಲಿಲ್ಲ. ಬೇರೆ ಸ್ಪೆಲ್ಲಿಂಗ್ ಪ್ರಯತ್ನಿಸಿ — ಉದಾಹರಣೆಗೆ, ಪದವನ್ನು ಕನ್ನಡ ಲಿಪಿಯಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ. &middot; No matches found. Try another spelling.</p>';
  }
  function binaryPrefix(arr, q) {
    var lo = 0, hi = arr.length;
    while (lo < hi) { var mid = (lo + hi) >> 1; if (arr[mid] < q) lo = mid + 1; else hi = mid; }
    return lo;
  }

  function search(q) {
    q = (q || '').trim();
    var box = $('results');
    if (!box) return;
    if (!q) { box.innerHTML = ''; return; }
    box.innerHTML = '<p class="muted">ಹುಡುಕುತ್ತಿದ್ದೇನೆ…</p>';
    if (isKannada(q)) {
      var head = q.charAt(0);
      var fi = MANIFEST.heads[head];
      if (fi === undefined) { box.innerHTML = '<p class="muted">ಆ ಅಕ್ಷರದಿಂದ ಶುರುವಾಗುವ ಪದಗಳಿಲ್ಲ.</p>'; return; }
      loadFile(fi).then(function (words) {
        var exact = [], pref = [], contains = [];
        for (var i = 0; i < words.length; i++) {
          var w = words[i][0];
          if (w === q) exact.push(i);
          else if (w.indexOf(q) === 0) pref.push(i);
          else if (w.indexOf(q) !== -1) contains.push(i);
          if (exact.length + pref.length >= 20) break;
        }
        var idx = exact.concat(pref, contains).slice(0, 20);
        var items = idx.map(function (wi) {
          var e = words[wi]; return { w: e[0], phone: e[1], defs: e[2] };
        });
        renderGroups([{ title: 'ಕನ್ನಡ → ಇಂಗ್ಲಿಷ್', items: items }]);
      }).catch(function () { box.innerHTML = '<p class="muted">ನಿಘಂಟಿನ ಮಾಹಿತಿ load ಆಗಲಿಲ್ಲ. ಮತ್ತೊಮ್ಮೆ ಪ್ರಯತ್ನಿಸಿ. &middot; Could not load dictionary data. Please try again.</p>'; });
      return;
    }
    var lq = fold(q);
    // Latin input: romanized Kannada AND English, in parallel.
    var phoneJob = loadPhone().then(function (ph) {
      var refs = [], seen = {};
      variants(lq).forEach(function (vq) {
        var start = binaryPrefix(ph.p, vq);
        for (var i = start; i < ph.p.length && ph.p[i].indexOf(vq) === 0 && refs.length < 20; i++) {
          var r = ph.r[i];
          var list = Array.isArray(r) ? r : [r];
          list.forEach(function (v) {
            if (!seen[v]) { seen[v] = true; refs.push([Math.floor(v / 100000), v % 100000]); }
          });
        }
      });
      return resolveRefs(refs);
    }).catch(function () { return []; });
    var engJob = loadReverse(lq).then(function (rev) {
      var keys = Object.keys(rev).filter(function (k) { return k.indexOf(lq) === 0; });
      keys.sort(function (a, b) { return a.length - b.length || (a < b ? -1 : 1); });
      var refs = [], seen = {};
      keys.slice(0, 8).forEach(function (k) {
        rev[k].forEach(function (ref) {
          var key = ref[0] + ':' + ref[1];
          if (!seen[key] && refs.length < 20) { seen[key] = true; refs.push(ref); }
        });
      });
      return resolveRefs(refs);
    }).catch(function () { return []; });
    Promise.all([phoneJob, engJob]).then(function (res) {
      renderGroups([
        { title: 'ರೋಮನ್ ಕನ್ನಡ → ಇಂಗ್ಲಿಷ್', items: res[0] },
        { title: 'ಇಂಗ್ಲಿಷ್ → ಕನ್ನಡ', items: res[1] }
      ]);
    });
  }

  // ---- browse by letter ----
  var browseState = { fi: null, words: [], shown: 0 };
  function buildLetters() {
    var box = $('letters');
    if (!box) return;
    var heads = Object.keys(MANIFEST.heads);
    heads.sort(function (a, b) {
      var ia = ORDER.indexOf(a), ib = ORDER.indexOf(b);
      return (ia === -1 ? 999 : ia) - (ib === -1 ? 999 : ib);
    });
    box.innerHTML = heads.map(function (h) {
      var n = MANIFEST.headCounts[h] || 0;
      return '<button type="button" class="letter-btn" data-head="' + esc(h) + '">' + esc(h) +
        '<small>' + (n >= 1000 ? (n / 1000).toFixed(1) + 'k' : n) + '</small></button>';
    }).join('');
    box.addEventListener('click', function (ev) {
      var btn = ev.target.closest('.letter-btn');
      if (btn) browseLetter(btn.getAttribute('data-head'), btn);
    });
  }
  function browseLetter(head, btn) {
    var box = $('browse-results');
    var fi = MANIFEST.heads[head];
    document.querySelectorAll('.letter-btn').forEach(function (b) { b.classList.remove('active'); });
    if (btn) btn.classList.add('active');
    box.innerHTML = '<p class="muted">' + esc(head) + ' ಅಕ್ಷರದಿಂದ ಶುರುವಾಗುವ ಪದಗಳು load ಆಗುತ್ತಿವೆ…</p>';
    loadFile(fi).then(function (words) {
      browseState = { fi: fi, words: words, shown: 0, head: head };
      renderBrowse(true);
    });
  }
  function renderBrowse(reset) {
    var box = $('browse-results');
    var st = browseState;
    var per = 100;
    if (reset) { box.innerHTML = ''; st.shown = 0; }
    var end = Math.min(st.words.length, st.shown + per);
    var h = '';
    for (var i = st.shown; i < end; i++) {
      (function (wi) {
        var e = st.words[wi];
        h += '<div class="browse-word" data-wi="' + wi + '"><span class="b-kn">' + esc(e[0]) + '</span>' +
          '<span class="b-ph">' + esc(e[1] || '') + '</span></div>';
      })(i);
    }
    box.insertAdjacentHTML('beforeend', h);
    st.shown = end;
    var more = box.querySelector('.more-btn');
    if (more) more.remove();
    if (st.shown < st.words.length) {
      box.insertAdjacentHTML('beforeend',
        '<button type="button" class="more-btn">ಇನ್ನಷ್ಟು ತೋರಿಸಿ (' +
        (st.words.length - st.shown).toLocaleString('en-IN') + ' ಬಾಕಿ)</button>');
      box.querySelector('.more-btn').addEventListener('click', function () { renderBrowse(false); });
    }
  }
  function bindBrowseExpand() {
    var box = $('browse-results');
    if (!box) return;
    box.addEventListener('click', function (ev) {
      var row = ev.target.closest('.browse-word');
      if (!row || ev.target.closest('.more-btn')) return;
      var next = row.nextElementSibling;
      if (next && next.classList.contains('browse-defs')) { next.remove(); return; }
      var e = browseState.words[+row.getAttribute('data-wi')];
      var div = document.createElement('div');
      div.className = 'browse-defs';
      div.innerHTML = '<ol>' + e[2].slice(0, 5).map(function (d) {
        return '<li><span class="pos">' + esc(posLabel(d[0])) + '</span> ' + esc(d[1]) + '</li>';
      }).join('') + '</ol>' + (e[2].length > 5 ? '<p class="r-more">+' + (e[2].length - 5) + ' ಇನ್ನಷ್ಟು ಅರ್ಥಗಳು</p>' : '');
      row.after(div);
    });
  }

  // ---- word of the day ----
  function wordOfDay() {
    var box = $('word-of-day');
    if (!box || !COMMON.length) return;
    var now = new Date();
    var doy = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
    var w = COMMON[doy % COMMON.length];
    box.innerHTML = '<div class="wod-card"><p class="eyebrow">ಇಂದಿನ ಪದ</p>' +
      '<div class="wod-kn">' + esc(w.kn) + '</div>' +
      '<p class="wod-en">' + esc(w.en) + '</p>' +
      '<a class="btn" href="words/' + w.slug + '.html">ಅರ್ಥಗಳು ಮತ್ತು ಅನುವಾದಗಳು ನೋಡಿ</a></div>';
  }

  // ---- wire up ----
  function init() {
    var input = $('q');
    if (input) {
      var t = null;
      input.addEventListener('input', function () {
        clearTimeout(t);
        t = setTimeout(function () { search(input.value); }, 250);
      });
      $('go').addEventListener('click', function () { search(input.value); });
      input.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') search(input.value);
      });
      var params = new URLSearchParams(window.location.search);
      var q = params.get('q');
      if (q) { input.value = q; search(q); }
    }
    buildLetters();
    bindBrowseExpand();
    wordOfDay();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
