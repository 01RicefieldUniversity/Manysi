# Ма̄ньси ла̄тыӈ – manysi nyelv magyaroknak

Kezdő manysi (vogul) nyelvlecke magyar anyanyelvűeknek. Böngészőben fut, telepítés és szerver nélkül. A tananyag az északi manysi szoszvai irodalmi normáját követi.

## Mit tud most

- **Cirill ábécé gyakorló** – 50 betűkártya hat csoportban (ismerős betűk, hamis barátok, új betűk, a manysi írás sajátosságai, betűkapcsolatok, jövevényszavak betűi), mindegyik magyaros átírással, kiejtési megjegyzéssel és példaszóval.
- **Négyféle feladat**, tízkérdéses körökben: betű → hang, hang → betű, szóolvasás, szókirakó.
- **2. lecke: rokon szavak** – 33 igazolt manysi–magyar szópár négy témában, a fő hangmegfelelésekkel és kétféle feladattal.
- **3–8. lecke** – számok, névmások és kettes szám, család és birtoklás, igék, természet és helyragok, párbeszéd és kultúra; mindegyik kétféle feladattal.
- **Kiejtés és átírás** – az átírás táblázata, buktatók, és hivatkozások oda, ahol manysi beszéd hallgatható. Felolvasás a programban nincs.
- **Források** – honnan származnak a szavak, és mennyire megbízhatók.
- **Animált háttér** – magyar fiú sólyommal és manysi lány rénszarvassal; hóesés, a nappal estébe fordul.
- A haladás a böngészőben tárolódik.

Minden lecke szabadon, bármilyen sorrendben megnyitható.

## Használat

Nyisd meg az `index.html` fájlt egy böngészőben. Internet nem kell hozzá.

GitHub Pages-en is közzétehető: *Settings → Pages → Deploy from a branch → main / (root)*. Privát repónál ehhez fizetős GitHub-csomag kell, vagy a repót nyilvánossá kell tenni.

## Felépítés

| Fájl | Mi van benne |
| --- | --- |
| `index.html` | az oldal váza, benne a beillesztett háttérrajz |
| `css/style.css` | megjelenés |
| `js/data.js` | betűk, szavak, átírási táblázat (generált) |
| `js/app.js` | nézetek és feladatok |
| `img/hatter.svg` | az animált háttér önálló fájlként (generált) |
| `img/borito.png`, `img/borito-allo.png` | megosztási borító fekvő és álló formában (`tools/borito.py` állítja elő) |
| `img/csik-app-logo.svg` | a Csík App logó |
| `adatok/manysi-alapszokincs.csv` | 156 soros alapszókincs, soronként ellenőrzési státusszal |
| `adatok/manysi-forrasok.md` | forrásjegyzék, átírási szabályok, nyitott kérdések |
| `tools/adat.py` | a `js/data.js` előállítása a szólistából és a betűk leírásából |
| `tools/hatter.py` | a háttérrajz előállítása és beillesztése az `index.html`-be |

## Módosítás

- **Új szó:** sor az `adatok/manysi-alapszokincs.csv` fájlba, majd `python3 tools/adat.py`.
- **Leckék szövege:** a `tools/adat.py`-ban (`ROKON`, `TOBB`).
- **Betűkártya szövege, példaszava:** a `tools/adat.py` elején, majd ugyanez a parancs.
- **Háttérrajz:** a `tools/hatter.py`-ban, majd `python3 tools/hatter.py`. Ez az `img/hatter.svg`-t és az `index.html` megfelelő részét is frissíti.

A cirill gyakorló szavas feladatai csak olyan szót használnak, amelynél a szólista „legalább két forrás egyezik” státuszt ad.

## Felhasznált anyagok

- [Northern Mansi – Hungarian dictionary](https://github.com/giellalt/dict-mns-hun), GiellaLT / UiT, CC BY 4.0.
- Dellert, J. és mtsai (2020): [NorthEuraLex 0.9](http://www.northeuralex.org), CC BY 4.0.
- [UraLex](https://github.com/lexibank/uralex), uráli alapszókincs-adatbázis, CC BY 4.0 – a rokon szavak igazolásához.
- [GiellaLT lang-mns](https://github.com/giellalt/lang-mns) – a ragozott alakok ellenőrző táblái.
- Gugán Katalin (főszerk.): *Hanti hadak, manysi mesék: kalauz legközelebbi nyelvrokonainkhoz.*
- Wikipédia: *Northern Mansi*, *Mansi alphabets* (CC BY-SA).

A tananyagot nyelvész még nem lektorálta; a nyitott kérdések az `adatok/manysi-forrasok.md` végén vannak.
