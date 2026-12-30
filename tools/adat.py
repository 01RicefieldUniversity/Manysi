#!/usr/bin/env python3
"""A js/data.js előállítása: betűk (itt, kézzel írva) + szavak (adatok/manysi-alapszokincs.csv).

Futtatás a repó gyökeréből:  python3 tools/adat.py
A betűkártyák példaszavai a szólistából jönnek, így az átírásuk és a jelentésük nem térhet el tőle.
"""
import csv, json, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
NFC = lambda s: unicodedata.normalize("NFC", s)

rows = list(csv.DictReader(open(ROOT / "adatok" / "manysi-alapszokincs.csv", encoding="utf-8-sig")))
BY = {}
for r in rows:
    BY.setdefault(NFC(r["manysi (cirill)"]), r)   # azonos alakúaknál az első (ат = öt)
ST = {"legalább két forrás egyezik": 2, "több forrásban megvan, de az alak eltér": 1, "egy forrás": 0}

def ex(word):
    """Példaszó a szólistából: [cirill, átírás, magyar]."""
    r = BY[NFC(word)]
    return [NFC(word), r["átírás (tervezet)"], r["magyar"].split(";")[0].split("(")[0].strip()]

def L(up, lo, t, note, example=None):
    return {"up": NFC(up), "lo": NFC(lo), "t": t, "note": note, "ex": example}

GROUPS = [
 {"id": "ismeros", "title": "Ismerős betűk", "lead": "Úgy néznek ki és nagyjából úgy is hangzanak, ahogy a latin betűs írásban megszoktad.", "letters": [
    L("А", "а", "a", "Rövid, ajakkerekítés nélküli hang, közelebb a magyar á-hoz, mint az a-hoz.", ex("ат")),
    L("К", "к", "k", "Mint a magyar k.", ex("кол")),
    L("М", "м", "m", "Mint a magyar m.", ex("ам")),
    L("О", "о", "o", "Mint a magyar o.", ex("тот")),
    L("Т", "т", "t", "Mint a magyar t.", ex("та")),
 ]},
 {"id": "hamis", "title": "Hamis barátok", "lead": "Ismerős az alakjuk, de mást jelölnek, mint a latin betűs írásban. Ezekre figyelj a legjobban.", "letters": [
    L("В", "в", "w", "Nem b! Két ajakkal képzett hang, mint az angol w.", ex("вит")),
    L("Н", "н", "n", "Nem h! Ez az n.", ex("нам")),
    L("Р", "р", "r", "Nem p! Ez a pergetett r.", ex("ракв")),
    L("С", "с", "sz", "Nem c és nem k! Ez a magyar sz.", ex("сам")),
    L("У", "у", "u", "Nem y! Ez az u.", ex("сун")),
    L("Х", "х", "h", "Nem x! Erős, torokban képzett h, mint a „doh” végén.", ex("хум")),
    L("Е", "е", "je / e", "Szó elején és magánhangzó után je. Mássalhangzó után e, és az előtte álló л, н, с, т hangot meglágyítja.", ex("минуӈкве")),
 ]},
 {"id": "uj", "title": "Új betűk", "lead": "Ezeknek az alakja is új. A hangjuk nagy részét a magyarból ismered.", "letters": [
    L("Г", "г", "g", "Réshang: lágyabb, „hörgősebb”, mint a magyar g.", ex("пыг")),
    L("И", "и", "i", "Mint a magyar i. Előtte az л, н, с, т lehet lágy is: нила = nyila.", ex("китыг")),
    L("Й", "й", "j", "Mint a magyar j.", ex("касай")),
    L("Л", "л", "l", "Mint a magyar l.", ex("лов")),
    L("П", "п", "p", "Mint a magyar p.", ex("паль")),
    L("Ы", "ы", "i / ə", "Az első szótagban hátrébb képzett i. Később elmosódó, rövid hang (ə), mint az angol „about” eleje.", ex("сым")),
    L("Э", "э", "e", "Zárt e. Nem lágyítja az előtte álló hangot.", ex("Паща о̄лэн!")),
    L("Я", "я", "ja", "Szó elején ja. Mássalhangzó után a, és lágyít: ня = nya.", ex("яныг")),
    L("Ю", "ю", "ju", "Szó elején ju. Mássalhangzó után u, és lágyít: лю = lyu.", ex("юрт")),
    L("Ё", "ё", "jo", "Szó elején jo. Mássalhangzó után o, és lágyít: нё = nyo.", ex("ёмас")),
    L("Щ", "щ", "szj", "Lágy sz, a lengyel ś-hez hasonló. Régebbi írásmódja: сь.", ex("щаквит")),
 ]},
 {"id": "manysi", "title": "A manysi írás sajátosságai", "lead": "Ezek az orosz ábécéből hiányoznak: az ӈ betű és a hosszú magánhangzók felülvonása. A hosszúság jelentést különböztet meg: сам ’szem’, са̄м ’sarok’.", "letters": [
    L("Ӈ", "ӈ", "ng", "Az „ing” n-je: a nyelv hátul zár, a g-t nem ejtjük külön.", ex("наӈ")),
    L("А̄", "а̄", "á", "Hosszú á.", ex("ка̄т")),
    L("О̄", "о̄", "ó", "Hosszú ó.", ex("во̄т")),
    L("Ӯ", "ӯ", "ú", "Hosszú ú.", ex("хӯл")),
    L("Ӣ", "ӣ", "í", "Hosszú í.", ex("вӣӈкве")),
    L("Э̄", "э̄", "é", "Hosszú é.", ex("э̄рыг")),
    L("Ы̄", "ы̄", "í", "Hosszú, hátrébb képzett í.", ex("вы̄гыр")),
    L("Е̄", "е̄", "jé / é", "Hosszú é; szó elején jé. Lágyít.", ex("пе̄с")),
    L("Ё̄", "ё̄", "jó", "Hosszú ó; szó elején jó. Lágyít.", ex("ё̄вт")),
    L("Ю̄", "ю̄", "jú", "Hosszú ú; szó elején jú. Lágyít.", ex("лю̄ль")),
    L("Я̄", "я̄", "já", "Hosszú á; szó elején já. Lágyít.", ex("я̄ӈк")),
    L("Ь", "ь", "lágyságjel", "Önálló hangja nincs: az előtte álló mássalhangzót lágyítja.", ex("ань")),
    L("Ъ", "ъ", "elválasztójel", "Önálló hangja nincs: szétválasztja a mássalhangzót és az utána álló я, ю, ё, е betűt."),
 ]},
 {"id": "parok", "title": "Betűkapcsolatok", "lead": "Két betű, egy hang. A magyar ny, ty, ly, sz mintájára könnyű megjegyezni őket.", "letters": [
    L("Нь", "нь", "ny", "Mint a magyar ny.", ex("ма̄нь")),
    L("Ть", "ть", "ty", "Mint a magyar ty."),
    L("Ль", "ль", "ly", "Lágy l, ahogy a régi magyarban a ly hangzott.", ex("паль")),
    L("Сь", "сь", "szj", "Lágy sz. Ugyanaz a hang, mint a щ: а̄сь = а̄щ ’apa’."),
    L("Кв", "кв", "kw", "Ajakkerekítéssel ejtett k.", ex("аква")),
    L("Ӈк", "ӈк", "nk", "Az ӈ a к előtt úgy hangzik, mint az n a „munka” szóban.", ex("пуӈк")),
 ]},
 {"id": "jovevenyek", "title": "Jövevényszavak betűi", "lead": "Csak orosz eredetű szavakban fordulnak elő, a manysi saját szavaiban nem. Ráérsz megtanulni őket.", "letters": [
    L("Б", "б", "b", "Mint a magyar b.", ["абрикос", "abrikosz", "sárgabarack"]),
    L("Д", "д", "d", "Mint a magyar d."),
    L("Ж", "ж", "zs", "Mint a magyar zs."),
    L("З", "з", "z", "Mint a magyar z.", ["газета", "gazeta", "újság"]),
    L("Ф", "ф", "f", "Mint a magyar f."),
    L("Ц", "ц", "c", "Mint a magyar c."),
    L("Ч", "ч", "cs", "Mint a magyar cs."),
    L("Ш", "ш", "s", "Mint a magyar s."),
 ]},
]

# Szavak a gyakorláshoz: [cirill, átírás, magyar, ellenőrzöttség (2/1/0), téma]
WORDS = [[NFC(r["manysi (cirill)"]), r["átírás (tervezet)"], r["magyar"], ST[r["ellenőrzés"]], r["téma"]] for r in rows]

ATIRAS = [
 ["а / а̄", "a / á", "mindkettő á-szerű, ajakkerekítés nélkül; az а rövid"],
 ["о / о̄ · у / ӯ · и / ӣ", "o / ó · u / ú · i / í", "mint a magyarban"],
 ["э, е / э̄, е̄", "e / é", "zárt e, illetve é"],
 ["ы", "i, illetve ə", "az első szótagban hátrébb képzett i; később elmosódó, rövid hang"],
 ["я, ю, ё, е", "ja, ju, jo, je", "szó elején és magánhangzó után; mássalhangzó után az előtte állót lágyítja"],
 ["в", "w", "két ajakkal képzett, mint az angol w"],
 ["х", "h", "erős, torokban képzett h"],
 ["г", "g", "réshang, nem a magyar g"],
 ["ӈ", "ng (к, х előtt n)", "mint az „ing” n-je"],
 ["кв", "kw", "ajakkerekítéses k"],
 ["нь, ть, ль", "ny, ty, ly", "a ль lágy l"],
 ["с", "sz", "mint a magyar sz"],
 ["щ, сь", "szj", "lágy sz"],
 ["й", "j", "mint a magyar j"],
]

def R(word, rokon, note="", hu=None):
    """Rokon szó: csak a szólistában „megerősítve” jelzésű párból."""
    r = BY[NFC(word)]
    assert r["rokonság státusza"] == "megerősítve", word
    return [NFC(word), r["átírás (tervezet)"], hu or r["magyar"].split(";")[0].split("(")[0].strip(), rokon, note]

ROKON = [
 {"title": "Az emberi test", "words": [
    R("сам", "szem"), R("паль", "fül", "Szó eleji п – f."), R("не̄лум", "nyelv", "A nyelv mint testrész."),
    R("пуӈк", "fej"), R("пуӈк", "fog", "Ugyanúgy hangzik, mint a ’fej’, de másik szó.", "fog"),
    R("ка̄т", "kéz", "Szóvégi т – z."), R("сым", "szív"), R("ма̄йт", "máj")]},
 {"title": "Természet, állatok, eszközök", "words": [
    R("вит", "víz", "Szóvégi т – z."), R("я̄ӈк", "jég", "Az ӈк helyén a magyarban g áll."), R("хӯл", "hal", "Szó eleji х – h."),
    R("а̄мп", "eb", "Az мп helyén a magyarban b áll."), R("лув", "ló", "Tárgyesetben a magyarban is előjön a v: lovat."),
    R("ня̄л", "nyíl"), R("тӯя", "tavasz"), R("во̄й", "vaj", "A manysi szó zsírt is jelent.")]},
 {"title": "Ember, igék, tulajdonságok", "words": [
    R("нэ̄", "nő"), R("нам", "név"), R("ӯлум", "álom"), R("минуӈкве", "megy", "Az -уӈкве a főnévi igenév végződése: ’menni’."),
    R("тэ̄ӈкве", "eszik"), R("аюӈкве", "iszik"), R("пилуӈкве", "fél", "Szó eleji п – f."), R("ёмас", "jó"),
    R("хоса", "hosszú", "Szó eleji х – h."), R("вы̄гыр", "vörös", "A manysi szó a vér szavunkkal is összefügg.")]},
 {"title": "Számok", "words": [
    R("китыг", "kettő", "Jelzőként кит – két."), R("хӯрум", "három", "Szó eleji х – h."), R("нила", "négy"),
    R("ат", "öt"), R("хо̄т", "hat", "Szó eleji х – h."), R("са̄т", "hét"), R("са̄т", "száz", "Ugyanúgy hangzik, mint a ’hét’. Szóvégi т – z.", "száz")]},
]
SZABALYOK = [
 ["х → h", "хӯл – hal, хӯрум – három, хоса – hosszú", "mély magánhangzó előtt, szó elején"],
 ["п → f", "паль – fül, пуӈк – fej, пилуӈкве – fél", "szó elején"],
 ["т → z", "ка̄т – kéz, вит – víz, са̄т – száz", "szó végén, magánhangzó után"],
 ["мп, ӈк → b, g", "а̄мп – eb, я̄ӈк – jég, пуӈк – fog", "a magyarból eltűnt az orrhang"],
]

LECKEK = [
 ["Cirill ábécé", "A manysi írás betűi, hat lépésben", "#abece"],
 ["Rokon szavak", "хӯл – hal, ка̄т – kéz, вит – víz", "#rokon"],
 ["Számok 1–10", "хӯрум, нила, ат, хо̄т…", None],
 ["Én, te, ő – és a kettes szám", "ам, наӈ, тав; ме̄н = mi ketten", None],
 ["Család és birtoklás", "ща̄нь, а̄щ, пыг, а̄ги", None],
 ["Egyszerű igék", "минуӈкве, о̄луӈкве, тэ̄ӈкве", None],
 ["Természet és állatok", "во̄р, я̄, са̄лы, лунт", None],
 ["Párbeszéd és kultúra", "Паща о̄лэн! Наӈ намын ма̄ныр?", None],
]

data = {"groups": GROUPS, "words": WORDS, "atiras": ATIRAS, "leckek": LECKEK, "rokon": ROKON, "szabalyok": SZABALYOK}
out = ("/* Generált fájl: tools/adat.py állítja elő az adatok/manysi-alapszokincs.csv-ből. Ne kézzel szerkeszd. */\n"
       "window.MANYSI = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
(ROOT / "js" / "data.js").write_text(out, encoding="utf-8")
print("data.js:", len(out), "bájt;", sum(len(g["letters"]) for g in GROUPS), "betűkártya;", len(WORDS), "szó")
