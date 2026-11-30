#!/usr/bin/env python3
"""Generate the CRPDR seed registry from the committed snapshot of the Holy
See's reference table of Roman Pontiffs.

Source snapshot: data/source/holy-father-table.html — the
<table id="holy-father"> element of
https://www.vatican.va/content/vatican/en/holy-father.html
(see data/source/README.md for provenance). The generator parses the snapshot,
never the live site, so generation is reproducible.

Usage:
  python3 scripts/generate_seed.py [repo_root]
"""

import html as html_entities
import json
import re
import sys
from pathlib import Path

SOURCE_URL = "https://www.vatican.va/content/vatican/en/holy-father.html"
SOURCE_RETRIEVED = "2026-07-31"

ROMAN_MONTHS = {
    "I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6,
    "VII": 7, "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12,
}
ROMAN_CHARS = set("IVXLCDM")
ROMAN_VALUES = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100, "d": 500, "m": 1000}

# The ID grammar (docs/schema-proposal.md §grammar): every minted ID must match.
ID_RE = re.compile(r"^rp:(petrus|[a-z]+(-[a-z]+)*-[ivxlcdm]+)$")

# Popes the source table lists under two names, plus spelling
# normalizations required for ID consistency. Canonical name first (the
# committee lean recorded in docs/schema-proposal.md), alternate kept as an
# alias attribute. Adeodatus is canonical because the table itself numbers
# "Adeodatus II" (row 77) against this pope's "I"; Callixtus is canonical
# because the table prints "Callistus I" but "Callixtus II/III", and
# identifiers require one spelling.
ALIASES = {
    "Anacletus or Cletus": ("Anacletus", ["Cletus"]),
    "Miltiades or Melchiades": ("Miltiades", ["Melchiades"]),
    "Deusdedit or Adeodatus I": ("Adeodatus I", ["Deusdedit"]),
    "Callistus I": ("Callixtus I", ["Callistus"]),
}

# Latin form of each regnal name, keyed by the English name as split from the
# source table (after ALIASES), with its Latin variants. Identifiers are minted
# from the Latin form (docs/schema-proposal.md, "Latin names"), for
# consistency with CRMEDR and the sibling registries: where the Martyrologium
# Romanum (2004) names a pope, its spelling is used (Agapitus, Antherus,
# Bonifatius, Caelestinus, Callistus, Hadrianus, Soter, Silvester, Xystus...),
# and each name keeps one spelling across all its ordinals, so the numbering
# still lines up (Xystus I-V, Callistus I-III). The labels stay English.
LATIN_NAMES = {
    "Adeodatus": ("Adeodatus", ["Deusdedit"]),
    "Adrian": ("Hadrianus", ["Adrianus"]),
    "Agapetus": ("Agapitus", ["Agapetus"]),
    "Agatho": ("Agatho", []),
    "Alexander": ("Alexander", []),
    "Anacletus": ("Anacletus", ["Cletus"]),
    "Anastasius": ("Anastasius", []),
    "Anicetus": ("Anicetus", []),
    "Anterus": ("Antherus", ["Anterus"]),
    "Benedict": ("Benedictus", []),
    "Boniface": ("Bonifatius", ["Bonifacius"]),
    "Caius": ("Caius", ["Gaius"]),
    "Callixtus": ("Callistus", ["Callixtus", "Calixtus"]),
    "Celestine": ("Caelestinus", ["Coelestinus"]),
    "Clement": ("Clemens", []),
    "Conon": ("Conon", []),
    "Constantine": ("Constantinus", []),
    "Cornelius": ("Cornelius", []),
    "Damasus": ("Damasus", []),
    "Dionysius": ("Dionysius", []),
    "Donus": ("Donus", ["Domnus"]),
    "Eleutherius": ("Eleutherius", []),
    "Eugene": ("Eugenius", []),
    "Eusebius": ("Eusebius", []),
    "Eutichianus": ("Eutychianus", ["Eutichianus"]),
    "Evaristus": ("Evaristus", []),
    "Fabian": ("Fabianus", []),
    "Felix": ("Felix", []),
    "Formosus": ("Formosus", []),
    "Francis": ("Franciscus", []),
    "Gelasius": ("Gelasius", []),
    "Gregory": ("Gregorius", []),
    "Hilarius": ("Hilarius", ["Hilarus"]),
    "Honorius": ("Honorius", []),
    "Hormisdas": ("Hormisdas", []),
    "Hyginus": ("Hyginus", []),
    "Innocent": ("Innocentius", []),
    "John": ("Ioannes", []),
    "John Paul": ("Ioannes Paulus", []),
    "Julius": ("Iulius", []),
    "Lando": ("Lando", []),
    "Leo": ("Leo", []),
    "Liberius": ("Liberius", []),
    "Linus": ("Linus", []),
    "Lucius": ("Lucius", []),
    "Marcellinus": ("Marcellinus", []),
    "Marcellus": ("Marcellus", []),
    "Marinus": ("Marinus", []),
    "Mark": ("Marcus", []),
    "Martin": ("Martinus", []),
    "Miltiades": ("Miltiades", ["Melchiades"]),
    "Nicholas": ("Nicolaus", []),
    "Paschal": ("Paschalis", []),
    "Paul": ("Paulus", []),
    "Pelagius": ("Pelagius", []),
    "Peter": ("Petrus", []),
    "Pius": ("Pius", []),
    "Pontianus": ("Pontianus", []),
    "Romanus": ("Romanus", []),
    "Sabinian": ("Sabinianus", []),
    "Sergius": ("Sergius", []),
    "Severinus": ("Severinus", []),
    "Silverius": ("Silverius", []),
    "Simplicius": ("Simplicius", []),
    "Siricius": ("Siricius", []),
    "Sisinnius": ("Sisinnius", []),
    "Sixtus": ("Xystus", ["Sixtus"]),
    "Soterus": ("Soter", ["Soterus"]),
    "Stephen": ("Stephanus", []),
    "Sylvester": ("Silvester", ["Sylvester"]),
    "Symmachus": ("Symmachus", []),
    "Telesphorus": ("Telesphorus", []),
    "Theodore": ("Theodorus", []),
    "Urban": ("Urbanus", []),
    "Valentine": ("Valentinus", []),
    "Victor": ("Victor", []),
    "Vigilius": ("Vigilius", []),
    "Vitalian": ("Vitalianus", []),
    "Zachary": ("Zacharias", []),
    "Zephyrinus": ("Zephyrinus", []),
    "Zosimus": ("Zosimus", []),
}

# Enrichments beyond the source table, applied after transcription and
# flagged in the emitted record's `note` field (docs/schema-proposal.md,
# open questions). The seed otherwise transcribes the table verbatim.
ENRICHMENTS = {
    "rp:petrus": {
        "secular_name": "Simon",
        "note": ("secular_name is an enrichment: the source table leaves the "
                 "cell blank, presumably because Peter's renaming (Mt 16:17; "
                 "Jn 1:42) was Christ's act, not a regnal-name choice at "
                 "election — elsewhere the table fills the cell precisely "
                 "when the pre-election name differs. birth_country is null: "
                 "the site of Bethsaida, northeast of the Sea of Galilee, "
                 "lies in territory whose modern attribution is contested."),
    },
    "rp:callistus-i": {
        "birthplace": "Rome?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank. Rome is a conjecture — marked "
                 "'?' as presumption, not attestation — since his recorded "
                 "life unfolds there, where he had been a slave (of "
                 "Carpophorus) before his ordination. The table prints "
                 "'Callistus I' (kept verbatim as label_en) but 'Callixtus' "
                 "for his successors; the spellings are interchangeable. The "
                 "ID uses the Latin 'Callistus' of the Martyrologium Romanum "
                 "for all three, with 'Callixtus' and 'Calixtus' kept as "
                 "Latin aliases."),
    },
    "rp:hormisdas-i": {
        "birthplace": "Frosinone",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank, but the Liber Pontificalis "
                 "attests 'Hormisda, natione Campanus, ex patre Iusto, de "
                 "civitate Frusinone' — Frusino (modern Frosinone) then lay "
                 "in the late-antique province of Campania. No '?': attested, "
                 "not conjectured. The table itself gives Frosinone as the "
                 "birthplace of his son Silverius (n. 58)."),
    },
    "rp:dionysius-i": {
        "birthplace": "Terranova da Sibari (Cosenza)?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table records 'Unknown'. Terranova da Sibari (province of "
                 "Cosenza) is a conjecture — marked '?' as presumption, not "
                 "attestation — resting on local tradition; the town lies in "
                 "the old Sybaris territory of Magna Graecia, consistent "
                 "with his Greek origins."),
    },
    "rp:theodorus-i": {
        "note": ("birth_country is null: ISO 3166-1 assigns no code covering "
                 "Jerusalem's internationally special status."),
    },
    "rp:benedictus-viii": {
        "birthplace": "Rome?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank. His 'of Tusculum' is a "
                 "dynastic designation (the Counts of Tusculum were Roman "
                 "aristocrats), not a birthplace; Rome is a conjecture — "
                 "marked '?' — with Tusculum a less securely attested "
                 "alternative."),
    },
    "rp:ioannes-xix": {
        "birthplace": "Rome?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank. The 'dei conti di Tuscolo' of "
                 "his secular name is a dynastic designation, not a "
                 "birthplace; Rome is a conjecture — marked '?' — he was "
                 "brother of Benedict VIII, of the Roman-based Tusculan "
                 "dynasty."),
    },
    "rp:benedictus-ix": {
        "birthplace": "Rome?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment covering "
                 "all three of his pontificates: the source table leaves the "
                 "cells blank. His 'of Tusculum' is a dynastic designation; "
                 "Rome is a conjecture — marked '?' — a reconstruction from "
                 "the family's Roman aristocratic position (son of Alberic "
                 "III, nephew of Benedict VIII and John XIX), not a "
                 "contemporary record."),
    },
    "rp:stephanus-ix": {
        "birthplace": "Lorraine?",
        "birth_country": "FR",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank. Lorraine is a regional "
                 "conjecture — marked '?' — no town is securely documented; "
                 "born Frederick, son of Gozelo I, Duke of Lower Lorraine, "
                 "of the Ardennes-Verdun dynasty. birth_country FR: the "
                 "core of historical Lorraine lies in modern France (Grand "
                 "Est), though Lotharingia at large spanned several modern "
                 "countries."),
    },
    "rp:callistus-ii": {
        "birthplace": "Quingey",
        "birth_country": "FR",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank. Quingey is his traditionally "
                 "accepted birthplace — no '?': specific and consistently "
                 "recorded. His 'Guy of Burgundy' refers to the County of "
                 "Burgundy (Franche-Comté), not the Duchy; Quingey is today "
                 "in the Doubs, France."),
    },
    "rp:benedictus-xv": {
        "birthplace": "Genoa",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the source "
                 "table leaves the cell blank, evidently an oversight — the "
                 "Holy See's own biography gives Genoa (vatican.va, "
                 "holy-father/benedetto-xv). No '?': attested. Local "
                 "accounts specify the family villa at Pegli, today within "
                 "Genoa."),
    },
    "rp:formosus-i": {
        "birthplace": "Rome?",
        "birth_country": "IT",
        "note": ("birthplace and birth_country are an enrichment: the "
                 "table's Birth cell records his episcopal see at election "
                 "('Bishop of Portus'), not a birthplace. Rome is a "
                 "conjecture — marked '?' as presumption, not attestation — "
                 "'probably a native of Rome, and must have been born about "
                 "816' (Catholic Encyclopedia)."),
    },
    "rp:damasus-ii": {
        "birth_country": "DE",
        "note": ("birth_country is an enrichment: the table's 'Tyrol' "
                 "reflects his see of Brixen; he was born Poppo at Pildenau "
                 "in Bavaria — the Liber Pontificalis styles him 'natione "
                 "Noricus, qui alio vocabulo Bayuuarius dicitur'."),
    },
}

# Modern ISO 3166-1 alpha-2 country of each birthplace string in the source
# table, mapped by the string as printed (docs/schema-proposal.md, "Birth
# country"): regions wholly within one modern country map to it; "Africa"
# (the Roman province) maps to its Carthaginian heartland; strings that name
# no mappable place, or places whose modern attribution is contested, map to
# None (with a per-record note via ENRICHMENTS where the reason is not
# self-evident). Every birthplace string that appears in the table MUST have
# an entry here — validate() enforces completeness.
_BIRTH_COUNTRY_GROUPS = (
    ("IT", (
        "Albano", "Albisola (Savona)", "Anagni", "Aquileia", "Ardea",
        "Baggio (Milano)", "Belluno", "Benevento", "Bleda or Galeata",
        "Blera, Tuscia", "Bologna", "Bosco (Alessandria)", "Campania",
        "Canino (Viterbo)", "Capriglia (Avellino)", "Carpineto Romano",
        "Celle (Savona)", "Cesena", "Cingoli", "Città di Castello", "Como",
        "Concesio (Brescia)", "Corsignano (Siena)", "Counts of Tusculum",
        "Desio (Milan)", "Fano", "Fiagnano (Imola)", "Florence", "Fondi",
        "Forno di Canale (Belluno)", "Frosinone", "Gaeta", "Gallese",
        "Gavignano (Rome)", "Genazzano", "Genoa", "Gravina",
        "Grottammare (Ascoli Piceno)", "Jenne (Rome)", "Lavagna (Genoa)",
        "Lisciano (Ascoli PIceno)", "Lucca", "Luni", "Marsican territory",
        "Milan", "Molise", "Montefano", "Monticelli di Genga (Fabriano)",
        "Naples", "Pavia", "Piacenza", "Pisa", "Pistoia", "Poli",
        "Riese (Treviso)", "Romano", "Rome", "Sabina", "Samnium",
        "Sant'Arcangelo di Romagna", "Sardinia", "Sarzana", "Segni",
        "Senigallia", "Sicily", "Siena", "Somma Lombarda",
        "Sotto il Monte (Bergamo)", "Spinazzola", "Sulmona", "Tivoli",
        "Todi", "Tossignano (Imola)", "Treviso", "Tuscia", "Urbino",
        "Venice",
    )),
    ("FR", (
        "Alsace", "Aquitaine", "Bourgogne", "Cahors",
        "Châtillon-sur-Marne", "France", "Grizac (Southern France)",
        "Maumont (Limousin)", "Monts (Limousin)",
        "Rosiers d'Egletons (Limousin)", "Saint-Gilles (Southern French)",
        "Saverdun (Southern France)", "Savoy", "Troyes",
        "Villandraut (Gironde)",
    )),
    ("DE", ("Marktl am Inn (Bavaria)", "Saxony", "Swabia")),
    ("GR", ("Greece", "Nicopolis (Epirus)")),
    ("SY", ("Syria", "Emesa (Syria)")),
    ("ES", ("Játiva (Valencia)", "Torre de Canals, Játiva (Valencia)")),
    ("HR", ("Dalmatia",)),
    ("PT", ("Lisbon",)),
    ("NL", ("Utrecht",)),
    ("GB", ("Abbot's Lagnley (Hertfordshire)",)),
    ("PL", ("Wadowice (Kraków)",)),
    ("US", ("Chicago",)),
    ("AR", ("Buenos Aires (Argentina)",)),
    ("TN", ("Africa",)),
    (None, (
        "Bethsaida of Galilee",   # contested modern attribution (note)
        "Jerusalem",              # no ISO code for its special status (note)
        "Bishop of Portus",       # an office; superseded by the
                                  # rp:formosus-i enrichment
        "Tyrol",                  # superseded by the rp:damasus-ii enrichment
        "Unknown",
    )),
)
BIRTH_COUNTRIES = {place: code
                   for code, places in _BIRTH_COUNTRY_GROUPS
                   for place in places}


def roman_to_int(s):
    total = 0
    values = [ROMAN_VALUES[ch] for ch in s]
    for i, v in enumerate(values):
        total += -v if i + 1 < len(values) and values[i + 1] > v else v
    return total


def clean_cell(cell):
    text = re.sub(r"<[^>]+>", "", cell)
    text = html_entities.unescape(text)  # &nbsp; -> \xa0 (matched by \s), &amp; etc.
    return re.sub(r"\s+", " ", text).strip()


def extract_rows(html):
    """Return the 267 data rows, each a list of 7 cleaned cell strings."""
    table = re.search(r'<table id="holy-father".*?</table>', html, re.S).group(0)
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S)
    return [
        [clean_cell(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
        for row in rows[1:]  # rows[0] is the column-header row
    ]


def split_name(label):
    """'Benedict IX' -> ('Benedict', 'ix', []); 'Francis' -> ('Francis', None, []).

    Aliased labels resolve through ALIASES first. Single-word names are never
    treated as ordinals (guards names like 'Mark')."""
    name, aliases = ALIASES.get(label, (label, []))
    parts = name.split()
    if len(parts) > 1 and set(parts[-1]) <= ROMAN_CHARS:
        return " ".join(parts[:-1]), parts[-1].lower(), aliases
    return name, None, aliases


def make_id(name, roman):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"rp:{slug}" if roman is None else f"rp:{slug}-{roman}"


def parse_date_iso(day, month, year):
    return f"{int(year):04d}-{ROMAN_MONTHS[month]:02d}-{int(day):02d}"


def parse_date(raw, role):
    """Parse one table date string into fields prefixed by `role` ('start' or
    'end'). Returns {} for any format that is not mechanically unambiguous —
    the caller always keeps the verbatim string in {role}_raw, so nothing is
    lost (schema rule: parsed fields only where parsing is trivial).

    Double dates ('13,19.III.2013') are election and inauguration; that
    semantic belongs to the BEGINNING column only, so they parse only when
    role == 'start'."""
    def key(suffix=""):
        return f"{role}_{suffix}" if suffix else role

    m = re.fullmatch(r"(\d+)\.([IVX]+)\.(\d+)", raw)
    if m:
        return {key(): parse_date_iso(m.group(1), m.group(2), m.group(3))}
    if role == "start":
        m = re.fullmatch(r"(\d+),(\d+)\.([IVX]+)\.(\d+)", raw)
        if m:
            return {key("elected"): parse_date_iso(m.group(1), m.group(3), m.group(4)),
                    key("inaugurated"): parse_date_iso(m.group(2), m.group(3), m.group(4))}
        m = re.fullmatch(r"(\d+)\.([IVX]+), ?(\d+)\.([IVX]+)\.(\d+)", raw)
        if m:
            return {key("elected"): parse_date_iso(m.group(1), m.group(2), m.group(5)),
                    key("inaugurated"): parse_date_iso(m.group(3), m.group(4), m.group(5))}
        m = re.fullmatch(r"(\d+)\.([IVX]+)\.(\d+), ?(\d+)\.([IVX]+)\.(\d+)", raw)
        if m:
            return {key("elected"): parse_date_iso(m.group(1), m.group(2), m.group(3)),
                    key("inaugurated"): parse_date_iso(m.group(4), m.group(5), m.group(6))}
    m = re.fullmatch(r"(\d+)", raw)
    if m:
        return {key(): f"{int(raw):04d}"}
    m = re.fullmatch(r"(\d+) or (\d+)", raw)
    if m:
        return {key("alternates"): [f"{int(m.group(1)):04d}", f"{int(m.group(2)):04d}"]}
    m = re.fullmatch(r"\.\.\. ?([IVX]+)\.(\d+)", raw)
    if m:
        return {key(): f"{int(m.group(2)):04d}-{ROMAN_MONTHS[m.group(1)]:02d}"}
    m = re.fullmatch(r"\.\.\. ?(\d+)", raw)
    if m:
        return {key(): f"{int(m.group(1)):04d}"}
    return {}


def build_persons(rows):
    """Fold the 267 pontificate rows into person records (one per pope).

    Ordinal rule (docs/schema-proposal.md): every ID carries a Roman-numeral
    ordinal, including sole holders of a name (forward stability) — except
    Peter, who is never styled with one."""
    persons = {}
    order = []
    for number, cells in enumerate(rows, 1):
        label = cells[1]
        name, roman, aliases = split_name(label)
        if name == "Peter" and roman is None:
            roman_final = None
        else:
            roman_final = roman or "i"
        name_la, aliases_la = LATIN_NAMES[name]
        pid = make_id(name_la, roman_final)
        pont = {"number": number,
                "start_raw": cells[2] or None,
                "end_raw": cells[3] or None}
        if cells[2]:
            pont.update(parse_date(cells[2], "start"))
        if cells[3]:
            pont.update(parse_date(cells[3], "end"))
        if pid in persons:
            persons[pid]["pontificates"].append(pont)
        else:
            persons[pid] = {
                "id": pid,
                "name": name,
                "name_la": name_la,
                "aliases_la": aliases_la,
                "ordinal": roman_to_int(roman_final) if roman_final else None,
                "roman": roman_final,
                "label_en": label,
                "aliases": aliases,
                "secular_name": cells[4] or None,
                "birthplace": cells[5] or None,
                "birth_country": BIRTH_COUNTRIES.get(cells[5]) if cells[5]
                                 else None,
                "century": int(cells[6]) if cells[6] else None,
                "pontificates": [pont],
                # cdcf-uri-scheme slugs stay English (its own scheme);
                # provisional for Peter: cdcf-uri-scheme §3.6.1 mandates the
                # ordinal; a Peter exception is proposed upstream
                "cdcf_person": "cdcf:person/pope-" + make_id(
                    name, roman_final or "i")[len("rp:"):],
            }
            order.append(pid)
    for pid, extra in ENRICHMENTS.items():
        persons[pid].update(extra)
    return [persons[p] for p in order]


def validate(persons, rows):
    ids = [p["id"] for p in persons]
    dupes = {i for i in ids if ids.count(i) > 1}
    assert not dupes, f"duplicate IDs: {dupes}"
    bad = [i for i in ids if not ID_RE.fullmatch(i)]
    assert not bad, f"IDs failing grammar: {bad}"
    total = sum(len(p["pontificates"]) for p in persons)
    assert total == len(rows), f"pontificate count {total} != row count {len(rows)}"
    enriched = {e["birthplace"] for e in ENRICHMENTS.values()
                if "birthplace" in e}
    unmapped = {p["birthplace"] for p in persons
                if p["birthplace"] and p["birthplace"] not in BIRTH_COUNTRIES
                and p["birthplace"] not in enriched}
    assert not unmapped, f"birthplaces missing from BIRTH_COUNTRIES: {unmapped}"


def render_markdown(persons):
    """Render the registry as a human-readable markdown table, one row per
    pontificate in succession order (so a pope with multiple pontificates
    repeats his ID). Dates are the source table's strings verbatim; the
    parsed forms live in data/pontiffs.json."""
    total = sum(len(p["pontificates"]) for p in persons)
    rows = sorted(((pont["number"], p, pont)
                   for p in persons for pont in p["pontificates"]),
                  key=lambda row: row[0])
    lines = [
        "# Roman Pontiffs",
        "",
        f"{len(persons)} canonical IDs covering the {total} pontificates of "
        "the Holy See's [reference table of Roman Pontiffs]"
        f"({SOURCE_URL}), from Peter to the reigning pope. One row per "
        "pontificate, in succession order: `N` is the succession number in "
        "the source table, so a pope with multiple pontificates (Benedict IX) "
        "repeats his ID. Dates are the source table's strings verbatim — the "
        "parsed forms are in [`data/pontiffs.json`](../data/pontiffs.json). "
        "Identifiers carry their Roman-numeral ordinal even where the "
        "`Papal name` label is bare (`rp:franciscus-i` — \"Francis\"): usage "
        "attaches \"I\" to a regnal name only once a later pope takes the "
        "same name, and identifiers, unlike labels, must not change when "
        "that happens — so the ordinal is minted from the start, `rp:petrus` "
        "being the sole exception. All IDs are drafts pending committee "
        "review ([schema proposal](../docs/schema-proposal.md)).",
        "",
        "The `Secular name` column follows the source table's own logic: it "
        "is filled only when the pre-election name differs from the papal "
        "name — first at n. 56 (John II, born Mercurio, 533, the first pope "
        "to change his name) — and for every pope from the eleventh century "
        "onward, once taking a regnal name had become the custom and the "
        "column also records the family name. A blank therefore means the "
        "pope reigned under his own name, not that the name is unknown. Two "
        "popes born Pietro — John XIV (n. 136) and Sergius IV (n. 142) — "
        "changed their names out of reverence for the Apostle; no pope has "
        "ever taken the name Peter. Peter's own secular name, Simon "
        "(Mt 16:17; Jn 1:42), is an enrichment beyond the table, which "
        "leaves that cell blank — presumably because his renaming was "
        "Christ's act, not a regnal-name choice at election. `Country` is "
        "the ISO 3166-1 alpha-2 code of the modern country of the place of "
        "birth, mapped by the registry from the `Birth` string (blank where "
        "the cell names no mappable place or the modern attribution is "
        "contested — the mapping policy and per-record notes are in the "
        "schema proposal and in `data/pontiffs.json`).",
        "",
        "| N | ID | Latin name | Papal name | Beginning of pontificate "
        "| End of pontificate | Secular name | Birth | Country |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for number, p, pont in rows:
        latin = p["name_la"] + (" " + p["roman"].upper() if p["roman"]
                                else "")
        lines.append("| {} | `{}` | {} | {} | {} | {} | {} | {} | {} |".format(
            number, p["id"], latin, p["label_en"],
            pont["start_raw"] or "", pont["end_raw"] or "",
            p["secular_name"] or "", p["birthplace"] or "",
            p["birth_country"] or ""))
    lines += [
        "",
        "**Orthography.** Identifiers are minted from the Latin form of "
        "the regnal name (the `Latin name` column), for consistency with "
        "CRMEDR and the sibling registries; the `Papal name` column remains "
        "the table's verbatim English text. Where the Martyrologium Romanum "
        "(2004) names a pope, its spelling is used, and each name keeps one "
        "spelling across all its ordinals: the table prints \"Callistus I\" "
        "but \"Callixtus II\" and \"Callixtus III\", and the registry mints "
        "`rp:callistus-i`, `rp:callistus-ii` and `rp:callistus-iii`; the "
        "Martyrologium writes \"Xystus\" for Sixtus I–III, so Sixtus IV and V "
        "are `rp:xystus-iv` and `rp:xystus-v`. The other spellings are kept "
        "as Latin aliases in `data/pontiffs.json`.",
    ]
    return "\n".join(lines) + "\n"


def main():
    repo_root = (Path(sys.argv[1]) if len(sys.argv) > 1
                 else Path(__file__).resolve().parent.parent)
    html = (repo_root / "data" / "source" / "holy-father-table.html"
            ).read_text(encoding="utf-8")
    rows = extract_rows(html)
    persons = build_persons(rows)
    validate(persons, rows)

    def has_parsed(pont, col):
        return any(k == col or (k.startswith(col + "_") and k != col + "_raw")
                   for k in pont)

    raw_only = sum(1 for p in persons for pont in p["pontificates"]
                   for col in ("start", "end")
                   if pont[col + "_raw"] and not has_parsed(pont, col))
    out = {
        "$comment": ("CRPDR seed registry: draft canonical IDs for the Roman "
                     "Pontiffs, generated from the Holy See's reference table "
                     "(see data/source/README.md). All IDs are drafts pending "
                     "committee review (docs/schema-proposal.md)."),
        "id_scheme": "rp:<latin-name>-<roman> (sole exception: rp:petrus)",
        "source": {"url": SOURCE_URL, "retrieved": SOURCE_RETRIEVED},
        "person_count": len(persons),
        "pontificate_count": len(rows),
        "entries": persons,
    }
    dest = repo_root / "data" / "pontiffs.json"
    dest.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")
    md_dest = repo_root / "registry" / "pontiffs.md"
    md_dest.parent.mkdir(exist_ok=True)
    md_dest.write_text(render_markdown(persons), encoding="utf-8")
    print(f"wrote {dest} and {md_dest}: {len(persons)} persons, "
          f"{len(rows)} pontificates; {raw_only} date strings kept raw-only")


if __name__ == "__main__":
    main()
