"""Bible books in canonical order (Protestant canon) with their shelf group.

Used by build.py to sort and group the series on the start page. A series finds
its book through the OSIS code of its source file (series/<slug>/source/<OSIS>-source.txt).
Group labels live in strings.py (keys shelf_<group> and testament_<ot|nt>).
"""

_GROUPS = [
    ("ot", "law", "Gen Exod Lev Num Deut"),
    ("ot", "history", "Josh Judg Ruth 1Sam 2Sam 1Kgs 2Kgs 1Chr 2Chr Ezra Neh Esth"),
    ("ot", "wisdom", "Job Ps Prov Eccl Song"),
    ("ot", "major", "Isa Jer Lam Ezek Dan"),
    ("ot", "minor", "Hos Joel Amos Obad Jonah Mic Nah Hab Zeph Hag Zech Mal"),
    ("nt", "gospels", "Matt Mark Luke John"),
    ("nt", "acts", "Acts"),
    ("nt", "paul", "Rom 1Cor 2Cor Gal Eph Phil Col 1Thess 2Thess 1Tim 2Tim Titus Phlm"),
    ("nt", "hebrews", "Heb"),
    ("nt", "general", "Jas 1Pet 2Pet 1John 2John 3John Jude"),
    ("nt", "revelation", "Rev"),
]

BOOKS = {}       # OSIS -> {"testament", "group", "canon"}
GROUP_ORDER = []  # group keys in canonical order
_i = 0
for testament, group, names in _GROUPS:
    GROUP_ORDER.append(group)
    for osis in names.split():
        _i += 1
        BOOKS[osis] = {"testament": testament, "group": group, "canon": _i}

# Book names per language, for references in thematic series (series without one book).
_NAMES = {
    "af": "Genesis|Eksodus|Levitikus|Numeri|Deuteronomium|Josua|Rigters|Rut|1 Samuel|2 Samuel|1 Konings|2 Konings|1 Kronieke|2 Kronieke|Esra|Nehemia|Ester|Job|Psalm|Spreuke|Prediker|Hooglied|Jesaja|Jeremia|Klaagliedere|Esegiël|Daniël|Hosea|Joël|Amos|Obadja|Jona|Miga|Nahum|Habakuk|Sefanja|Haggai|Sagaria|Maleagi|Matteus|Markus|Lukas|Johannes|Handelinge|Romeine|1 Korintiërs|2 Korintiërs|Galasiërs|Efesiërs|Filippense|Kolossense|1 Tessalonisense|2 Tessalonisense|1 Timoteus|2 Timoteus|Titus|Filemon|Hebreërs|Jakobus|1 Petrus|2 Petrus|1 Johannes|2 Johannes|3 Johannes|Judas|Openbaring",
    "de": "1. Mose|2. Mose|3. Mose|4. Mose|5. Mose|Josua|Richter|Rut|1. Samuel|2. Samuel|1. Könige|2. Könige|1. Chronik|2. Chronik|Esra|Nehemia|Ester|Hiob|Psalm|Sprüche|Prediger|Hoheslied|Jesaja|Jeremia|Klagelieder|Hesekiel|Daniel|Hosea|Joel|Amos|Obadja|Jona|Micha|Nahum|Habakuk|Zefanja|Haggai|Sacharja|Maleachi|Matthäus|Markus|Lukas|Johannes|Apostelgeschichte|Römer|1. Korinther|2. Korinther|Galater|Epheser|Philipper|Kolosser|1. Thessalonicher|2. Thessalonicher|1. Timotheus|2. Timotheus|Titus|Philemon|Hebräer|Jakobus|1. Petrus|2. Petrus|1. Johannes|2. Johannes|3. Johannes|Judas|Offenbarung",
    "en": "Genesis|Exodus|Leviticus|Numbers|Deuteronomy|Joshua|Judges|Ruth|1 Samuel|2 Samuel|1 Kings|2 Kings|1 Chronicles|2 Chronicles|Ezra|Nehemiah|Esther|Job|Psalm|Proverbs|Ecclesiastes|Song of Songs|Isaiah|Jeremiah|Lamentations|Ezekiel|Daniel|Hosea|Joel|Amos|Obadiah|Jonah|Micah|Nahum|Habakkuk|Zephaniah|Haggai|Zechariah|Malachi|Matthew|Mark|Luke|John|Acts|Romans|1 Corinthians|2 Corinthians|Galatians|Ephesians|Philippians|Colossians|1 Thessalonians|2 Thessalonians|1 Timothy|2 Timothy|Titus|Philemon|Hebrews|James|1 Peter|2 Peter|1 John|2 John|3 John|Jude|Revelation",
}
_ORDER = [o for _, _, names in _GROUPS for o in names.split()]
NAMES = {lang: dict(zip(_ORDER, s.split("|"))) for lang, s in _NAMES.items()}
assert all(len(v) == 66 for v in NAMES.values())
