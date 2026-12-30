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


# ------------------------------------------------------------------ 3–8. lecke
MAC = "\u0304"
# Magyaros átírás (lásd adatok/manysi-forrasok.md, 6. pont)
PAL={'л':'ly','н':'ny','т':'ty','с':'szj'}
CON={'б':'b','в':'w','г':'g','д':'d','ж':'zs','з':'z','й':'j','к':'k','л':'l','м':'m','н':'n','ӈ':'ng','п':'p','р':'r','с':'sz','т':'t','ф':'f','х':'h','ц':'c','ч':'cs','ш':'s','щ':'szj'}
PLAIN={'а':('a','á'),'о':('o','ó'),'у':('u','ú'),'и':('i','í'),'э':('e','é')}
IOT={'я':('a','á'),'ю':('u','ú'),'ё':('o','ó'),'е':('e','é')}
def translit(word):
    d=NFC(word.lower()).replace('ӣ','и'+MAC).replace('ӯ','у'+MAC); out=[]; i=0; seen=False; prev=''
    chars=[]
    while i<len(d):
        ch=d[i]; lng=(i+1<len(d) and d[i+1]==MAC); chars.append((ch,lng)); i+=2 if lng else 1
    n=len(chars); j=0
    while j<n:
        ch,lng=chars[j]; nxt=chars[j+1][0] if j+1<n else ''
        if ch in ' -': out.append(ch); seen=False; prev=''; j+=1; continue
        if ch in CON:
            if ch in PAL and nxt=='ь': out.append(PAL[ch]); j+=2; prev='c'; continue
            if ch in PAL and nxt in IOT: out.append(PAL[ch]); prev='pal'; j+=1; continue
            if ch=='ӈ' and nxt and nxt in 'кх': out.append('n'); prev='c'; j+=1; continue
            out.append(CON[ch]); prev='c'; j+=1; continue
        if ch in 'ьъ': prev='sep'; j+=1; continue
        if ch in PLAIN: out.append(PLAIN[ch][1 if lng else 0]); seen=True; prev='v'; j+=1; continue
        if ch=='ы': out.append('í' if lng else ('i' if not seen else 'ə')); seen=True; prev='v'; j+=1; continue
        if ch in IOT:
            v=IOT[ch][1 if lng else 0]
            out.append(v if prev in ('pal',) or (prev=='c' and ch=='е') else 'j'+v); seen=True; prev='v'; j+=1; continue
        out.append(ch); j+=1
    return ''.join(out)


for r in rows:   # az átíró a szólistával egyezzen; a нила az egyetlen kézi kivétel
    if NFC(r["manysi (cirill)"]) != "нила":
        assert translit(NFC(r["manysi (cirill)"])).lower() == r["átírás (tervezet)"].lower(), r

def F(cyr, hu, note=""):
    """Ragozott alak vagy mondat; a cirill alak forrásból való, az átírás gépi."""
    cyr = NFC(cyr)
    t = " ".join((lambda x: x[0].upper() + x[1:] if w[0].isupper() else x)(translit(w)) for w in cyr.split(" "))
    return [cyr, t, hu, note]

def V(word, hu=None, note="", show=None):
    """Szó a szólistából; a show a leckében megjelenő magyar megfelelő, ha eltér a szólistáétól."""
    r = next(r for r in rows if NFC(r["manysi (cirill)"]) == NFC(word) and (hu is None or r["magyar"].startswith(hu)))
    return [NFC(word), r["átírás (tervezet)"], show or hu or r["magyar"].split(";")[0].split("(")[0].strip(), note]

def N(word, digit, note=""):
    w = BY.get(NFC(word))
    return [NFC(word), w["átírás (tervezet)"] if w else translit(NFC(word)), str(digit), note]

def S(title, words, lead="", quiz=True):
    return {"title": title, "lead": lead, "words": words, "quiz": quiz}

TOBB = [
 {"id": "szamok", "title": "Számok", "lead": "A manysi számok többsége a magyar számok rokona. Az 1, a 9 és a 10 neve nem az.", "sections": [
    S("Egytől tízig", [N("аква", 1, "Főnév előtt: акв."), N("китыг", 2, "Főnév előtt: кит."), N("хӯрум", 3), N("нила", 4), N("ат", 5, "Ugyanígy hangzik a ’nem’ szó is."),
      N("хо̄т", 6, "Ugyanígy hangzik a ’hol?’ szó is."), N("са̄т", 7, "A 100 neve ugyanez."), N("нёлолов", 8), N("онтолов", 9), N("лов", 10)]),
    S("Tizenegytől tizenkilencig", [N("аквхуйплов", 11), N("атхуйплов", 15), N("онтоловхуйплов", 19)],
      "Az egyes szám kerül előre, utána a -хуйплов következik. A magyarban fordítva van: tizen-öt, de ат-хуйплов. A többi ugyanígy képezhető. Más forrás -хойплов alakot ír."),
    S("Tízesek", [N("хус", 20), N("ва̄т", 30), N("налиман", 40), N("атпан", 50, "A -пан a magyar -ven párja."), N("хо̄тпан", 60), N("са̄тлов", 70), N("нёлса̄т", 80), N("онтырса̄т", 90), N("са̄т", 100, "Pontosítva: яныг са̄т, szó szerint ’nagy száz’.")]),
 ]},
 {"id": "nevmasok", "title": "Én, te, ő – és a kettes szám", "lead": "A manysiban három nyelvtani szám van: egyes, kettes és többes. A kettes számot akkor használják, ha pontosan két emberről vagy dologról van szó.", "sections": [
    S("Személyes névmások", [V("ам", "én"), V("наӈ", "te"), V("тав", "ő"), V("ме̄н", "mi ketten"), V("нэ̄н", "ti ketten"), V("тэ̄н", "ők ketten"),
      V("ма̄н", "mi (többen)"), V("на̄н", "ti (többen)"), V("та̄н", "ők (többen)")], "A manysi sem tesz különbséget nő és férfi között: a тав mindkettő."),
    S("Egy, kettő, sok", [F("кол", "ház"), F("колыг", "két ház"), F("колыт", "házak"), F("а̄мп", "kutya"), F("а̄мпыг", "két kutya"), F("а̄мпыт", "kutyák"), F("са̄лы", "rénszarvas"), F("са̄лыиг", "két rénszarvas"), F("са̄лыт", "rénszarvasok")],
      "A kettes szám végződése -г, a többesé -т. Mássalhangzó után ы kerül eléjük. A manysi -т a magyar -k szerepét tölti be."),
    S("Mutató és kérdő szavak", [V("ты", "ez"), V("та", "az"), V("хоӈха", "ki?"), V("ма̄ныр", "mi?"), V("хо̄т", "hol?"), V("хоталь", "hová?"), V("манах", "hány?")]),
 ]},
 {"id": "csalad", "title": "Család és birtoklás", "lead": "A manysi a birtokost ugyanúgy a szó végén jelöli, mint a magyar: колум = házam.", "sections": [
    S("Család, emberek", [V("ща̄нь", "anya"), V("а̄щ", "apa"), V("пыг", "fiú"), V("а̄ги", "lány"), V("ня̄врам", "gyerek"), V("каӈк", "báty"), V("а̄пщи", "öcs"), V("увщи", "nővér"),
      V("э̄ква", "asszony"), V("о̄йка", "férj"), V("хум", "férfi"), V("юрт", "barát"), V("э̄лмхо̄лас", "ember")], "A báty és az öcs a manysiban is két külön szó."),
    S("Az én házam, a te házad", [F("колум", "házam"), F("колын", "házad"), F("колэ", "háza"), F("колме̄н", "kettőnk háza"), F("колув", "házunk"), F("коланыл", "a házuk")],
      "Az -ум és a magyar -m, valamint a többes -ув és a magyar -unk ugyanazt a feladatot látja el. Az, hogy ’kettőnk háza’, külön végződést kap."),
    S("Magánhangzó után rövidebb", [F("са̄лым", "rénszarvasom"), F("са̄лын", "rénszarvasod"), F("са̄лытэ", "rénszarvasa"), F("э̄квам", "feleségem"), F("э̄кван", "feleséged"), F("э̄кватэ", "felesége")],
      "Ha a szó magánhangzóra végződik, csak -м, -н, -тэ járul hozzá. Az э̄ква birtokos raggal feleséget jelent."),
 ]},
 {"id": "igek", "title": "Egyszerű igék", "lead": "A szótári alak végződése -уӈкве vagy -ӈкве; ez a magyar -ni megfelelője. A ragok a személyt jelölik, ahogy a magyarban.", "sections": [
    S("Alapigék", [V("минуӈкве", "megy", show="menni"), V("ёхтуӈкве", "megérkezik", show="megérkezni"), V("о̄луӈкве", "él; van", show="élni, lenni"), V("тэ̄ӈкве", "eszik", show="enni"), V("аюӈкве", "iszik", show="inni"), V("хуюӈкве", "alszik", show="aludni"), V("сунсуӈкве", "néz", show="nézni"), V("хӯлуӈкве", "hall", show="hallani"),
      V("ла̄вуӈкве", "mond", show="mondani"), V("потыртаӈкве", "beszél", show="beszélni"), V("миӈкве", "ad", show="adni"), V("вӣӈкве", "vesz", show="venni"), V("ва̄руӈкве", "csinál", show="csinálni"), V("ӯнлуӈкве", "ül", show="ülni"), V("лю̄люӈкве", "áll", show="állni"), V("э̄руптаӈкве", "szeret", show="szeretni")]),
    S("Dolgozom, dolgozol…", [F("рӯпитэ̄гум", "dolgozom"), F("рӯпитэ̄гын", "dolgozol"), F("рӯпиты", "dolgozik"), F("рӯпитыме̄н", "ketten dolgozunk"), F("рӯпитэ̄г", "ketten dolgoznak"),
      F("рӯпитэ̄в", "dolgozunk"), F("рӯпитэгы̄н", "dolgoztok", "Akkor is, ha ketten vagytok."), F("рӯпитэ̄гыт", "dolgoznak")], "A рӯпитаӈкве ’dolgozik’ jelen ideje. A jelen idő jele az -э̄г-."),
    S("Nézek és nézem", [F("сунсэ̄гум", "nézek"), F("сунсылум", "nézem"), F("сунсэ̄гын", "nézel"), F("сунсылын", "nézed"), F("сунсы", "néz"), F("сунсытэ", "nézi")],
      "A manysiban is van alanyi és tárgyas ragozás, akárcsak a magyarban. A legtöbb európai nyelvben nincs ilyen különbség."),
    S("Eszem, ettem", [F("тэ̄гум", "eszem"), F("тэ̄гын", "eszel"), F("тэ̄г", "eszik"), F("тэ̄сум", "ettem"), F("тэ̄сын", "ettél"), F("тэ̄с", "evett")], "A múlt idő jele az -с-."),
 ]},
 {"id": "termeszet", "title": "Természet és állatok", "lead": "Az erdő, a folyó és a rénszarvas világa, meg az a három rag, amellyel megmondhatod, hol vagy, hová mész és honnan jössz.", "sections": [
    S("Táj és időjárás", [V("во̄р", "erdő"), V("я̄", "folyó"), V("тӯр", "tó"), V("йӣв", "fa"), V("а̄хвтас", "kő"), V("на̄й", "tűz"), V("тӯйт", "hó"), V("ракв", "eső"), V("во̄т", "szél"), V("хо̄тал", "nap"), V("э̄тпос", "hold"), V("ма̄", "föld")]),
    S("Évszakok", [V("тӯя", "tavasz"), V("тув", "nyár"), V("таквс", "ősz"), V("та̄л", "tél", "Évet is jelent.")]),
    S("Állatok", [V("са̄лы", "rénszarvas"), V("янгуй", "jávorszarvas"), V("во̄рто̄лнут", "medve", "Körülíró név: szó szerint nagyjából ’erdőben élő’."), V("охсар", "róka"), V("со̄выр", "nyúl"), V("лэ̄ӈын", "mókus"), V("лунт", "lúd"), V("хотаӈ", "hattyú"), V("сорт", "csuka")]),
    S("Hol? Hová? Honnan?", [F("колт", "a házban"), F("колн", "a házba"), F("колныл", "a házból"), F("ха̄пт", "a csónakban"), F("ха̄пн", "a csónakba"), F("ха̄пныл", "a csónakból")],
      "A -т a hol, a -н a hová, a -ныл a honnan kérdésre felel. Ahol a magyar -ban, -on és -nál között választ, ott a manysinak elég egyetlen rag."),
 ]},
 {"id": "parbeszed", "title": "Párbeszéd és kultúra", "lead": "Az eddigi szavakból már összeáll egy rövid beszélgetés.", "sections": [
    S("Köszönés, bemutatkozás", [F("Паща о̄лэн!", "Szia!", "Egy embernek."), F("Паща о̄лэ̄н!", "Sziasztok!", "Több embernek."), F("Наӈ намын ма̄ныр?", "Mi a neved?"), F("Ам намум …", "A nevem …"),
      F("Пӯмащипа!", "Köszönöm!"), F("О̄с ёмас ӯлум!", "Viszontlátásra!"), F("Ёмас ӯлум!", "Jó éjszakát!", "Szó szerint: jó álmot. Az ёмас és az ӯлум is rokon a magyar párjával.")]),
    {"title": "Beszélgetés", "lead": "", "words": [], "quiz": False, "dialog": [
      ["Anna"] + F("Паща о̄лэн!", "Szia!")[:3], ["Dani"] + F("Паща о̄лэн! Наӈ намын ма̄ныр?", "Szia! Mi a neved?")[:3],
      ["Anna"] + F("Ам намум Анна. Наӈ намын ма̄ныр?", "A nevem Anna. Neked mi a neved?")[:3], ["Dani"] + F("Ам намум Дани.", "A nevem Dani.")[:3],
      ["Anna"] + F("Пӯмащипа! О̄с ёмас ӯлум!", "Köszönöm! Viszontlátásra!")[:3]]},
    S("Rövid mondatok", [F("Тав ёмас хум.", "Ő jó ember.", "A manysi itt sem tesz ki létigét."), F("Холытан ма̄н ӯсн ат минэ̄в.", "Holnap nem megyünk a városba.", "Az ат a tagadószó, közvetlenül az ige előtt áll."),
      F("А̄мпе хо̄т?", "Hol a kutyája?"), F("Во̄рн минас.", "Az erdőbe ment.")]),
    {"title": "A manysikról", "lead": "", "words": [], "quiz": False, "points": [
      "A manysikat régebben voguloknak hívták. A ма̄ньси név és a magyar népnév első fele közös eredetű.",
      "A 2020–2021-es orosz népszámláláson 2229-en vallották anyanyelvüknek a manysit. Ma már csak az északi változatot beszélik.",
      "Az egyetlen manysi nyelvű újság a Лӯима̄ сэ̄рипос (’Északi hajnal’), 1989 óta jelenik meg.",
      "A medve szent állat, ezért nem nevezik nevén, hanem körülírják: во̄рто̄лнут.",
      "A manysi nyelv kutatásában magyarok is úttörők voltak: Reguly Antal az 1840-es években, Munkácsi Bernát az 1880-as évek végén gyűjtött náluk énekeket és szövegeket."]},
 ]},
]

LECKEK = [
 ["Cirill ábécé", "A manysi írás betűi, hat lépésben", "#abece"],
 ["Rokon szavak", "хӯл – hal, ка̄т – kéz, вит – víz", "#rokon"],
 ["Számok", "хӯрум, нила, ат, хо̄т…", "#szamok"],
 ["Én, te, ő – és a kettes szám", "ам, наӈ, тав; ме̄н = mi ketten", "#nevmasok"],
 ["Család és birtoklás", "ща̄нь, а̄щ, пыг, а̄ги", "#csalad"],
 ["Egyszerű igék", "минуӈкве, о̄луӈкве, тэ̄ӈкве", "#igek"],
 ["Természet és állatok", "во̄р, я̄, са̄лы, лунт", "#termeszet"],
 ["Párbeszéd és kultúra", "Паща о̄лэн! Наӈ намын ма̄ныр?", "#parbeszed"],
]

data = {"groups": GROUPS, "words": WORDS, "atiras": ATIRAS, "leckek": LECKEK, "rokon": ROKON, "szabalyok": SZABALYOK, "tobb": TOBB}
out = ("/* Generált fájl: tools/adat.py állítja elő az adatok/manysi-alapszokincs.csv-ből. Ne kézzel szerkeszd. */\n"
       "window.MANYSI = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
(ROOT / "js" / "data.js").write_text(out, encoding="utf-8")
print("data.js:", len(out), "bájt;", sum(len(g["letters"]) for g in GROUPS), "betűkártya;", len(WORDS), "szó")
