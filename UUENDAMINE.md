# UUENDAMINE – automaatse uuendaja tööjuhend

See juhend on mõeldud AI-uuendajale, mis käivitub ajastatult **iga 2 nädala järel**. Järgi samme täpselt.

## Põhireeglid (ära riku)
1. **Muuda fakti ainult siis, kui sul on uus allikas.** Iga muudetud või lisatud fakti juurde lisa allika link.
2. **Ära kustuta fakti**, kui sul pole allikat, mis näitab, et fakt on muutunud või kehtetu. Kui fakt tundub vananenud, aga kinnitust pole, lisa märge "⚠ kontrollimata (uuendus KKKK-KK-PP: ...)".
3. **Märgi ebakindlus.**
   - "⚠ kontrollimata": allikas on eelnõu, sekundaarne allikas või see pole täielikult loetav.
   - "⚠ allikad lahknevad": kaks allikat ütlevad erinevat.
   - Kui ametlik allikas lahendab varasema ⚠ märke, eemalda märge ja lisa ametliku allika link.
4. **Eelista ametlikku allikat.** Järjekord: Riigi Teataja → pria.ee → PTA/Keskkonnaamet → PIKK/METK → meedia.
5. **Ära pushi `main`-harusse.** Tee alati uus haru ja pull request.
6. **Kui midagi ei muutunud, ära tee midagi.** Ära loo haru, commit'i ega PR-i. Ära uuenda "Seisuga" kuupäevi.
7. **Ära lisa sisse isikuandmeid, reklaami ega PRIA logo.** Ära muuda tööriista "ametlikuks".

## Sammud

### 1. Ettevalmistus
- Loe läbi `pollumehe-nouded/references/allikad.md` (jälgitavad aktid ja allikad) ning kõik teised viitefailid.
- Pane kirja tänane kuupäev (KKKK-KK-PP).

### 2. Riigi Teataja aktide kontroll
Kontrolli iga akti tabelist "Jälgitavad õigusaktid" (`allikad.md` § 5).
1. Kui `grupiId` on tühi, leia akt:
   - Kasuta RT viidet (kui see on olemas): päri `https://www.riigiteataja.ee/public-api/api/v1/akt/{id}/xml` või akti JSON-metaandmed.
   - Kui viidet pole, otsi akt riigiteataja.ee-st pealkirja ja numbri järgi.
   - Kanna `grupiId` tabelisse.
   - Tehniline märkus: kasuta GET-päringut (HEAD suunab sisselogimisele). Puuduv ID annab HTTP 500. Vastuste 429 või 5xx korral oota ja proovi uuesti.
2. Loe metaandmetest välja `kehtivId` ja `kehtivuseAlgus`. Võrdle neid tabelis eelmisel korral salvestatuga.
3. **Kui `kehtivId` on uus** (uus redaktsioon):
   - Ava uus redaktsioon (`/blob-html` või `/xml`).
   - Võrdle viitefailides selle aktiga seotud numbreid ja kuupäevi: kg/ha, kuupäevad, meetrid, protsendid, €/ha.
   - Muuda ainult neid fakte, mis tekstis tegelikult muutusid. Viita uuele redaktsioonile.
4. **FAOLEX-i numbrid.** Veeseaduse alamaktide (nr 45, nr 59) ja taimekaitseseaduse numbrid pärinevad 2019. ja 2023. aasta FAOLEX-i koopiatest. Kui saad kehtiva RT teksti kätte:
   - võrdle need numbrid;
   - kinnitatud numbritelt eemalda ⚠ märge;
   - erinevad numbrid paranda ja lisa RT viide.
5. **Eelnõud.** Kontrolli, kas need on vastu võetud ja kas neile on RT viide:
   - määruse nr 68 muudatus (HPK 1, mahe);
   - TaimKS muudatus (elektrooniline arvestus alates 1.01.2027).
6. **Uued määrused.** Otsi uusi määrusi, mis puudutavad ÜPP strateegiakava 2023–2027 toetusi, kriisiabi või 2027. aasta muudatusi. Kriisiabi tuleb alati uue määrusega.
7. Uuenda tabelis veerud `grupiId`, kehtiv `kehtivId` (märkusena) ja "Viimati kontrollitud".

### 3. PRIA kontroll
1. **Toetuste ajakava:** https://www.pria.ee/infokeskus/toetuste-ajakava. Kontrolli uusi ja muutunud voore. Kui 2027. aasta kuupäevad on avaldatud, asenda failis `kalender.md` märked "⚠ 2027 pole avaldatud".
2. **Uudised:** https://www.pria.ee/uudised. Otsi määrasid, maksete aega, taotlusvoore, e-põlluraamatut ja seiret.
3. **Toetuste lehed** (`allikad.md` § 2): KSM, ÖKO, MAHE, PINNAVESI, NPT, üldinfo. Kui tekib uue aasta leht (nt `...-2027`), loe see läbi.
4. **"Abiks taotlejale" PDF-id.** Otsi uusi versioone (uus `AAAA-KK` kaust või järelliide `_0`, `_1`, `_2`). Kui leiad uue versiooni, võrdle olulisi numbreid ja tähtaegu.
5. **Lõplikud ühikumäärad** (tavaliselt november–detsember) ja ühikumäärade Excel. Uuenda `toetused.md`.
6. **KSM-i hindamismaatriksid.** Uue versiooni korral uuenda vähenduste protsendid.
7. **E-põlluraamat.** Uus juhend või avalik andmevahetusliides? Kas see on muutunud kõigile kohustuslikuks?

### 4. PTA ja muud allikad
- **PTA** (pta.agri.ee): taimekaitsevahendite registri avaandmete aadress ja formaat (praegu ⚠ teadmata). Kontrolli ka tunnistuse ja pritsi kontrolli nõuete muudatusi.
- **Keskkonnaamet:** KOTKAS-e teatiste muudatused, NTA piiride muudatused.
- **EL:** määruse 2025/2649 rakendamine Eestis (30 ha HPK 7 erand, HPK 4) ja 2028+ ÜPP edenemine.

### 5. Viitefailide uuendamine
- Muuda ainult neid ridu, mille kohta on uus allikas.
- Uuenda muudetud failide päises rida `Seisuga: KKKK-KK-PP` tänasele kuupäevale. Muutmata failide kuupäeva ära muuda.
- Kui fakt muutus, jäta vana väärtus vajadusel sulgudesse ("varem X"), et kasutaja näeks muutust.
- Kui muutus mõjutab `SKILL.md`, `chatgpt/juhend.md` või `README.md` sisu (nt uus fail või uus reegel), uuenda ka neid. `chatgpt/juhend.md` peab jääma alla 8000 tähemärgi.

### 6. CHANGELOG ja koondfail
1. Lisa faili `pollumehe-nouded/CHANGELOG.md` algusesse kirje `## KKKK-KK-PP`. Iga muudatuse kohta kirjuta üks rida: mis muutus, vana → uus väärtus, allika link.
2. Käivita `python3 scripts/build_koond.py`. See uuendab faili `koond.md`.
3. Uuenda `.skill` ZIP, kui see on repos olemas (ZIP-i sees peab olema kaust `pollumehe-nouded/` ja selles `SKILL.md`).

### 7. Pull request
1. Loo haru `uuendus-KKKK-KK-PP`.
2. Tee commit selge eestikeelse sõnumiga, näiteks: "Uuendus 2027-01-07: KSM määrad, kalender 2027".
3. Ava pull request haru `main` vastu. Kirjelda PR-is **lihtsas eesti keeles**:
   - **Mis muutus**: loetelu, iga rea juures vana → uus ja allika link.
   - **Miks**: milline allikas näitas muutust (akti redaktsioon, PRIA uudis jne).
   - **Mis jäi ebakindlaks**: uued või alles jäänud ⚠ märked.
   - **Mida inimene peaks enne ühendamist üle vaatama.**
4. Ära ühenda PR-i ise. Ühendamise otsustab inimene.

### 8. Kui midagi ei muutunud
Lõpeta töö. Ära tee haru, commit'i ega PR-i. Võid kirjutada logisse ühe rea: "KKKK-KK-PP: kontrollitud, muudatusi ei leitud."

## Kui allikas pole kättesaadav
Kui Riigi Teataja, PRIA või PTA ei vasta, ära muuda selle allikaga seotud fakte. Kui mõni muu muudatus siiski tehakse, kirjuta PR-i, mis jäi kontrollimata.

## Riigi Teataja: töötavad päringud (kontrollitud 2026-12-11)
Tavalised riigiteataja.ee lehed annavad tühja JavaScripti lehe. Kasuta:
1. Kehtiva redaktsiooni ID otsimine: `https://www.riigiteataja.ee/api/oigusakt_otsing/1/otsi?dokument=seadus|määrus&tekst=terviktekst&pealkiri=<sõna>&kehtiv=<KKKK-KK-PP>&kehtivKehtetus=false&mitteJoustunud=false`
2. Tekst: `https://www.riigiteataja.ee/public-api/api/v1/akt/<id>/blob-html`
3. Metaandmed (kehtivId, grupiId): `https://www.riigiteataja.ee/public-api/api/v1/akt/<id>`
Iga jälgitava akti `grupiId` ja viimati kontrollitud `kehtivId` on failis `pollumehe-nouded/references/allikad.md`. Kui uus `kehtivId` erineb, loe uus tekst ja võrdle viitefailide numbritega. Jälgi eriti: TaimKS 01.06.2027 redaktsioon (124112026003) ja KeM nr 73 uus versioon 01.03.2027.
