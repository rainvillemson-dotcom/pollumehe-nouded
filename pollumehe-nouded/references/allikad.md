# Allikad: ametlikud allikad, masinloetav ligipääs ja jälgitavad õigusaktid

Seisuga: 2026-12-11

See fail näitab kahte asja:
1. **Kasutajale ja AI-le:** kust leida ametlik ja kehtiv tekst.
2. **Uuendajale (UUENDAMINE.md):** mida iga kahe nädala järel üle kontrollida.

## 1. Riigi Teataja (seadused ja määrused)
- **Hulgiallalaadimine.**
  - Asukoht: https://www.riigiteataja.ee/avaandmed/ERT/
  - Sisu: aastate kaupa XML-zipid, näiteks `xml.2024.zip` (~340 MB), `xml.2025.zip` (~2,45 GB), `xml.2026.zip` (~43,7 GB). Lisaks on seal ingliskeelsed versioonid, LOEMIND-failid ja kontrollsummad. Failid uuenevad regulaarselt; viimati nähtud kuupäev oli 06.12.2026.
  - Allikas: [RT avaandmed ERT](https://www.riigiteataja.ee/avaandmed/ERT/)
- **Avalik API (public-api).**
  - Akti HTML: `https://www.riigiteataja.ee/public-api/api/v1/akt/{id}/blob-html` ([näide](https://www.riigiteataja.ee/public-api/api/v1/akt/130062026009/blob-html))
  - Akti XML: `https://www.riigiteataja.ee/public-api/api/v1/akt/{id}/xml`
  - JSON-metaandmed sisaldavad välju `kehtivId`, `grupiId`, `lyhend`, `kehtivuseAlgus` ja `tolkeSeosId`. Akti XML-skeem on `tyviseadus_1_10.02.2010`.
  - Tehnilised nüansid:
    - HEAD-päring suunab sisselogimisele, seega kasuta GET-päringut.
    - Kui akti ID-d pole olemas, tagastatakse HTTP 500, mitte 404.
    - Vastuste 429 ja 5xx korral proovi uuesti.
  - Allikas: [henrikaavik/estonian-legal-ontology PR #742](https://github.com/henrikaavik/estonian-legal-ontology/pull/742)
  - ⚠ kontrollimata: API on mitteametlikult dokumenteeritud. Ametlikku Swaggerit, päringulimiite ega litsentsi ei leitud. JSON-metaandmete URL-tee on `public-api/api/v1/akt/{id}` (kontrollitud 2026-12-11).
- **Töötav ligipääs (kontrollitud 2026-12-11).** riigiteataja.ee lehed (`/akt/<id>`, `?leiaKehtiv`, `.pdf`) annavad alates 2026-06-01 ainult JavaScripti-kesta. Töötavad:
  - otsing, mis annab kehtiva redaktsiooni ID: `https://www.riigiteataja.ee/api/oigusakt_otsing/1/otsi?dokument=seadus|määrus&tekst=terviktekst&pealkiri=<sõna>&kehtiv=<AAAA-KK-PP>&kehtivKehtetus=false&mitteJoustunud=false&limiit=50` (vastuses `url: /akt/<id>.xml`, kehtivuse algus/lõpp);
  - tekst: `public-api/api/v1/akt/<id>/blob-html` (pikk tekst tuleb lugeda osade kaupa);
  - metaandmed (`kehtivId`, `grupiId`, `kehtivuseAlgus/Lopp`): `public-api/api/v1/akt/<id>`;
  - lisad: `https://www.riigiteataja.ee/aktilisa/...pdf` (lingid on blob-html-is).
  - Tulevase redaktsiooni leiad, kui paned `kehtiv=` tulevasele kuupäevale.
- **Muudatuste tuvastamine** (järeldus PR väljanimedest):
  - Jälgi iga akti grupi (`grupiId`) metaandmeid.
  - Uus `kehtivId` või uus `kehtivuseAlgus` tähendab uut redaktsiooni.
- **Peegel.** Riigi Teataja andmed on peegeldatud ka EL N-Lexis. — [N-Lex Eesti](https://n-lex.europa.eu/n-lex/info/info-ee/index?lang=et)

## 2. PRIA
- **Toetuste lehed.**
  - Kõik toetused: https://www.pria.ee/toetused
  - Ajakava: https://www.pria.ee/infokeskus/toetuste-ajakava (PRIA enda sõnul prognoos)
  - Uudised, sh igakuised voorude tulemused: https://www.pria.ee/uudised (näide: [märts 2026](https://www.pria.ee/uudised/loppenud-voorude-jooksvad-tulemused-marts-2026))
  - ⚠ kontrollimata: kas PRIA uudistel on RSS.
- **2026. aasta toetuste lehed.**
  - KSM: https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026
  - ÖKO: https://www.pria.ee/toetused/okoalade-toetus-2026
  - MAHE: https://pria.ee/toetused/mahepollumajandusliku-taimekasvatuse-toetus-ja-mahepollumajandusliku-loomakasvatuse-toetus-2026
  - PINNAVESI: https://www.pria.ee/toetused/pinnavee-kaitse-toetus-2026
  - NPT: https://www.pria.ee/toetused/noore-pollumajandustootja-pindalapohine-toetus-2026
  - Üldinfo: https://www.pria.ee/toetused/strateegiakava-2023-2027-otsetoetused-ja-maaelu-arengu-pindala-ja-loomapohised-toetused
- **"Abiks taotlejale" juhendid (PDF).**
  - Asukoht: `pria.ee/sites/default/files/AAAA-KK/<nimi>.pdf`.
  - Kui juhendit uuendatakse, lisandub failinimele järelliide `_0` või `_1`.
  - Teadaolevad versioonid:
    - [otsetoetuste-at-2026.pdf (2026-06)](https://www.pria.ee/sites/default/files/2026-06/otsetoetuste-at-2026.pdf)
    - [otsetoetuste-at-2026_1.pdf (2026-05)](https://pria.ee/sites/default/files/2026-05/otsetoetuste-at-2026_1.pdf)
    - [otsetoetuste-at-2026_0.pdf (2026-04)](https://www.pria.ee/sites/default/files/2026-04/otsetoetuste-at-2026_0.pdf)
    - [okokavade-at-2026_1.pdf](https://pria.ee/sites/default/files/2026-05/okokavade-at-2026_1.pdf)
    - [maaelu-arengu-2023-pindalatoetused_at_2026.pdf](https://pria.ee/sites/default/files/2026-05/maaelu-arengu-2023-pindalatoetused_at_2026.pdf)
  - Allikas: [PRIA PDF näide](https://pria.ee/sites/default/files/2026-05/otsetoetuste-at-2026_1.pdf)
- **Muud PRIA failid.**
  - [Kultuuride nimekiri 2026](https://www.pria.ee/sites/default/files/2026-03/kultuuride-nimekiri-2026.pdf)
  - KSM-i hindamismaatriksid: [2025](https://www.pria.ee/sites/default/files/2025-06/ksm-toetuse-nouete-hindamismaatriksid.pdf) ja [2026 docx](https://www.pria.ee/sites/default/files/2026-04/ksm-toetuse-nouete-hindamismaatriksid_2.docx). ⚠ 2026. aasta faili pole loetud.
  - Ühikumäärade Excel "Pindala- ja loomapõhiste toetuste ühikumäärad". ⚠ URL-i pole failides, avamata.
  - [e-põlluraamatu juhend 24.03.2026](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf)
  - [e-põlluraamatu arendusplaan](https://pria.ee/sites/default/files/2026-02/pria-e-polluraamatu-tarkvaraarenduste-plaan.pdf)
- **Kaardiandmed.**
  - Kaardiandmete leht: https://www.pria.ee/registrid/pria-kaardiandmed
  - Põllumassiivid on alla laaditavad (SHP, TAB, XLSX, CSV) ja uuenevad iga päev.
  - Veebikaart: https://kls.pria.ee/kaart/
  - Allikas: [PRIA kaardiandmed](https://www.pria.ee/registrid/pria-kaardiandmed)
- **Kaarditeenused.**
  - WMS: `https://kls.pria.ee/geoserver/pria_avalik/ows?service=WMS&request=GetCapabilities` (tasu puudub, piiranguid pole, kontakt gis@pria.ee)
  - INSPIRE LPIS WFS 2.0.0: `https://kls.pria.ee/geoserver/inspire_lpis/wfs?service=WFS&version=2.0.0&request=GetCapabilities`
  - Allikas: [PRIA WMS](https://kls.pria.ee/geoserver/pria_avalik/ows?service=WMS&request=GetCapabilities)
- **PRIA avaandmed riigi avaandmete portaalis:** https://avaandmed.eesti.ee/information-holders/pollumajanduse-registrite-ja-informatsiooni-amet
- **E-põlluraamatul avalikku API-t pole.** Andmeid saab liigutada ainult failide impordi ja ekspordi kaudu.
  - ⚠ kontrollimata: kas planeeritud NPK andmevahetusliides on käivitunud.
- **PRIA kontaktid** (allikad: [e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf); [PRIA AT 2026](https://www.pria.ee/sites/default/files/2026-04/otsetoetuste-at-2026_0.pdf)):
  - maa@pria.ee ja +372 737 7660 (e-põlluraamatu ja maa-alane abi);
  - info@pria.ee (vääramatu jõud);
  - pria@pria.ee (vaie).

## 3. Maa- ja Ruumiamet, Keskkonnaagentuur, Keskkonnaamet, PTA
- **Maa- ja Ruumiameti geoportaal:** https://geoportaal.maaruum.ee (vana aadress geoportaal.maaamet.ee suunab sinna ümber).
- **Avalikud kaarditeenused (WMS).** Allikas: [Geoportaal Public WMS/WFS](https://geoportaal.maaruum.ee/eng/services/public-wms-wfs-p346.html)
  - `https://kaart.maaamet.ee/wms/alus?`: mullakaart, kitsendused, kataster, ortofoto.
  - Lisaks `/wms/kaart`, `/wms/fotokaart`, `/wms/ajalooline` ja `/wms/aadressid`.
- **ETAK WFS 2.0.0** (veekogud jm): `https://gsavalik.envir.ee/geoserver/etak/wfs`. Ühe päringuga saab kuni 5000 objekti, seega kasuta lehekülgede kaupa pärimist.
- **Litsents.** Maa- ja Ruumiameti andmed on tasuta, ka äriliseks kasutuseks. Kasutamisel tuleb nimetada litsentsiandja, andmestik ja andmete kuupäev. — [Avaandmete litsents](https://geoportaal.maaruum.ee/avaandmete-litsents)
- **Kitsenduste kaart:** [kitsenduste infosüsteemi kaart](https://geoportaal.maaamet.ee/eng/overview-of-restrictions-information-system-web-map-p982.html)
- **Põllumassiivi kiht** on geoportaali kataloogis: [pria_pollumassiiv](https://geoportaal.maaamet.ee/index.php?fatlayerid=pria_pollumassiiv&lang_id=1&page_id=912&plugin_act=getfatlayerid)
- **Keskkonnaportaal ja EELIS.** Juhendid: [KKP kaardirakenduse juhend 2024](https://keskkonnaportaal.envir.ee/sites/default/files/Juhendid/KKP%20kaardirakenduse%20juhend_2024.pdf) ja [EELIS KRATT](https://eelis.ee/avalik/el_fil/KRATT_abiinfo.pdf).
  - ⚠ kontrollimata: kaitsealade ja Natura alade WFS-aadressid.
- **Keskkonnaameti KOTKAS** on mõeldud sõnnikuauna ja laotamise teatisteks. ⚠ URL-i pole failides.
- **PTA taimekaitsevahendite register.**
  - Registril on avaandmed: PRIA tõmbab need kord ööpäevas.
  - Õiguslik alus: registri põhimäärus (maaeluministri määrus nr 26, 2019) ja TaimKS § 80.
  - ⚠ kontrollimata: avaandmete URL, formaat ja väljad. Otsi PTA veebist (pta.agri.ee) ja avaandmed.eesti.ee-st.
  - Allikad: [PRIA e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf); [UNEP LEAP](https://leap.unep.org/en/countries/ee/national-legislation/regulation-no26-2019-statute-register-plant-protection-products)
- **Asukohapõhised piirangud kasutajale.** Massiivi täpsed piirangud (veekaitsevöönd, SPe3 puhver, põhjavesi, karst, NTA) näeb Digipõllumehe tasuta tööriistas https://pollupiirangud.ee. Sisesta seal oma massiivi number.

## 4. Nõustamine
- **METK (Maaelu Teadmuskeskus):** https://metk.agri.ee. Korraldab KSM-i mullaproovivõtjate koolitust ja tegeleb nõustamisega. — [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026)
- **PIKK (Põllumajandus-Kaubanduskoda):** https://www.pikk.ee. Avaldab infopäevade materjale.
- Nõustajate kontaktandmeid allikates ei olnud. Suuna kasutaja METK-i või PIKK-i veebilehele.

## 5. Jälgitavad õigusaktid teemade kaupa (uuendaja kontrollnimekiri)
Märkused:
- "RT viide" on kirjas ainult siis, kui see esines allikmaterjalis.
- `grupiId` ja kehtiv `kehtivId` täidab uuendaja esimesel käivitusel ja kannab need tabelisse.
- Kui RT viide puudub, otsi akt Riigi Teatajast pealkirja ja numbri järgi.

| Teema | Akt | RT viide (teada) | grupiId | Viimati kontrollitud |
|---|---|---|---|---|
| toetused | Maaeluministri 21.12.2022 määrus nr 71 (PST, ÜJT, NPT) | [129122022008](https://www.riigiteataja.ee/akt/129122022008) | – | – |
| toetused | Maaeluministri määrus nr 72 (TVK, PKV, SKT) | – | – | – |
| toetused | Maaeluministri 20.12.2022 määrus nr 67 (põllumassiivide register) | – | – | – |
| toetused | Maaeluministri 21.12.2022 määrus nr 75 (KSM) | – | – | – |
| toetused | Maaeluministri 23.12.2022 määrus nr 80 (ÖKO) | [129122022022](https://www.riigiteataja.ee/akt/129122022022) | – | – |
| toetused | Maaeluministri 23.12.2022 määrus nr 81 (MAHE) | – | – | – |
| toetused | Määrused nr 86, 87, 88 (27.12.2022; MULD, PÕHJAVESI, PINNAVESI) | – | – | – |
| toetused | Regionaalministri määrused nr 103 (18.12.2023, VPR), nr 41 (10.07.2023, SORT), nr 5 (20.01.2026, 2026. aastal avatud meetmed) | – | – | – |
| toetused | Maaeluministri määrused nr 53 (30.09.2022) ja nr 79 (23.12.2022); PM määrus nr 58 (03.05.2006); VV määrus nr 24 (31.01.2005); ELÜPS | – | – | – |
| toetused | ÖST-i õigusakt | ⚠ number teadmata | – | – |
| nõuetele vastavus | Maaeluministri 21.12.2022 määrus nr 68 (HPK/KM) | kehtiv [106052026004](https://www.riigiteataja.ee/akt/106052026004) (RT I, 06.05.2026, 4; jõust. 09.05.2026, tagasiulatuvalt 1.01.2026); [algtekst 129122022053](https://www.riigiteataja.ee/akt/129122022053.pdf); [Lisa 1 (kehtiv)](https://www.riigiteataja.ee/aktilisa/1060/5202/6004/REM_28042026_m21_Lisa1.pdf) | – | 2026-12-11 |
| nõuetele vastavus | Määruse nr 68 muudatus 2026 (HPK 1, mahe) | vastu võetud: RT I, 06.05.2026, 1 (sisaldub terviktekstis 106052026004) | – | 2026-12-11 |
| väetamine | **Veeseadus** (ülemakt: väetamine, veekaitsevöönd, põlluraamat, NTA) | kehtiv [111072026069](https://www.riigiteataja.ee/akt/111072026069) (RT I, 11.07.2026, 69; alates 01.10.2026); esmaavaldus RT I, 22.02.2019, 1 | 1046155 | 2026-12-11 |
| väetamine | Keskkonnaministri 03.10.2019 määrus nr 45 (väetise kasutamine ja hoidmine) | [104102019004](https://www.riigiteataja.ee/akt/104102019004) (RT I, 04.10.2019, 4; muutmata algtekst) | 1047783 | 2026-12-11 |
| väetamine | Keskkonnaministri 17.11.2021 määrus nr 50 (väetamisplaan) – asendas nr 59 | [119112021001](https://www.riigiteataja.ee/akt/119112021001) (RT I, 19.11.2021, 1) | 1052881 | 2026-12-11 |
| väetamine | ~~Keskkonnaministri 24.10.2019 määrus nr 59~~ (väetamisplaan, vedelsõnniku plaan) – **kehtetu alates 21.11.2021** | 129102019015 (RT I, 29.10.2019, 15) | 1047966 | 2026-12-11 |
| väetamine | Keskkonnaministri 08.10.2019 määrus nr 52 (põlluraamatu andmed ja kord; 10 päeva, 10 aastat) | [110102019001](https://www.riigiteataja.ee/akt/110102019001) (RT I, 10.10.2019, 1) | 1047840 | 2026-12-11 |
| väetamine | Keskkonnaministri 01.10.2019 määrus nr 47 (sügavallapanusõnniku auna teatis) | [105092025017](https://www.riigiteataja.ee/akt/105092025017) (RT I, 05.09.2025, 17) | – | 2026-12-11 |
| väetamine | Maaeluministri 30.09.2019 määrus nr 73 (sõnniku näitajad) | [101102019011](https://www.riigiteataja.ee/akt/101102019011), kehtib kuni 28.02.2027; uus redaktsioon 01.03.2027 | – | 2026-12-11 |
| väetamine | Keskkonnaministri 05.11.2021 määrus nr 49 (NTA määramine ja piirangud) – asendas VV 2019 määruse | [127122024024](https://www.riigiteataja.ee/akt/127122024024) (RT I, 27.12.2024, 24; alates 01.01.2025) | 1052847 | 2026-12-11 |
| väetamine | ~~VV 2019 NTA määrus ("nr 100")~~ – kehtis 13.12.2019–30.09.2021 | 110122019006 | – | 2026-12-11 |
| väetamine | Keskkonnaministri 26.04.2019 määrus nr 18 (kalde määramine, kaldega ala väetamise erandid) | [127122024023](https://www.riigiteataja.ee/akt/127122024023) (RT I, 27.12.2024, 3 kaudu; alates 01.01.2025) | – | 2026-12-11 |
| väetamine | Fosfaatväetiste / fosforitarbe klasside määrus nr 74 (30.09.2019), viidatud KM 1 juures | – | – | – |
| taimekaitse | Taimekaitseseadus | kehtiv [124112026002](https://www.riigiteataja.ee/akt/124112026002) (RT I, 24.11.2026, 2; 04.12.2026–31.05.2027); järgmine [124112026003](https://www.riigiteataja.ee/akt/124112026003) alates 01.06.2027 | 157600 | 2026-12-11 |
| taimekaitse | TaimKS muudatus (elektrooniline arvestus 1.01.2027) | **vastu võetud** 28.10.2026: RT I, 24.11.2026, 1 (jõust. 04.12.2026; osa punkte 01.06.2027) | – | 2026-12-11 |
| taimekaitse | Põllumajandusministri määrus nr 62 (ITK) | [107112013006](https://www.riigiteataja.ee/akt/107112013006) (parandus: mitte 105112013006) | – | 2026-12-11 |
| taimekaitse | PM 20.04.2006 määrus nr 49 (pritsi nõuded) | ⚠ võimalik järglane: "Taimekaitseseadme kasutamise, puhastamise, hooldamise ning hoidmise ohutusnõuded" [116122023004](https://www.riigiteataja.ee/akt/116122023004) | – | – |
| taimekaitse | Taimekaitseseadme korralise tehnilise kontrolli kord | [111062025002](https://www.riigiteataja.ee/akt/111062025002) (alates 01.07.2025) | – | 2026-12-11 |
| taimekaitse | Põllumajandusministri 29.11.2011 määrus nr 90 "Taimekaitsevahendi kasutamise ja hoiukoha täpsemad nõuded" (§ 4) | [128042020009](https://www.riigiteataja.ee/akt/128042020009) (RT I, 28.04.2020, 9) | – | 2026-12-11 |
| taimekaitse | Taimekaitsevahendite registri põhimäärus (maaeluminister) | [103102025011](https://www.riigiteataja.ee/akt/103102025011), kehtib kuni 31.01.2027 | – | 2026-12-11 |
| üldine | Karistusseadustik § 47 (trahviühik 8 €) | [109072026028](https://www.riigiteataja.ee/akt/109072026028) (kuni 31.12.2026; uus redaktsioon 01.01.2027) | – | 2026-12-11 |

**Märkus FAOLEX-i kohta (uuendatud 2026-12-11).** Veeseaduse, määruste nr 45, 49, 50, 52, 18, 47, 90 ning TaimKS-i võtmenumbrid on 2026-12-11 võrreldud kehtiva Riigi Teataja tekstiga (vt `kontroll-logi-2026-12-11.md`). Määrus nr 45 on muutmata, seega FAOLEX-i koopia vastab sellele. Määrus nr 59 on kehtetu. TaimKS-i sätted, mille juures failis ✅ pole, on endiselt FAOLEX-i 2023 koopiast. Koopiad:
- [FAOLEX nr 45](https://faolex.fao.org/docs/pdf/est206042.pdf)
- [FAOLEX nr 59](https://faolex.fao.org/docs/pdf/est206033.pdf)
- [FAOLEX TaimKS](https://faolex.fao.org/docs/pdf/est111175.pdf)

## 6. EL õigus
- [Määrus (EL) 2025/2649](https://eur-lex.europa.eu/eli/reg/2025/2649/oj) (lihtsustamine, jõus alates 1.1.2026). Selle teksti koopia: [boe.es PDF](https://boe.es/doue/2025/2649/L00001-00038.pdf)
- Määrused (EL) 2021/2115 ja 2021/2116 (ÜPP alus)
- Rakendusmäärus (EL) 2023/564 (taimekaitsevahendite arvestus)
- Määrus (EL) 2026/1768 (14.7.2026). ⚠ sisu pole loetud.
- [Euroopa Komisjoni lihtsustuspakett 23.01.2026](https://agriculture.ec.europa.eu/media/news/commission-delivers-further-cap-simplification-eur215-million-farmers-and-national-administrations-2026-01-23_en)
- [Strateegiakava v8.2 (september 2026)](https://www.agri.ee/sites/default/files/documents/2026-09/Euroopa%20Liidu%20%C3%BChise%20p%C3%B5llumajanduspliitika%20Eesti%20riiklik%20strateegiakava%202023-2027%20%28versioon%208.2%20koos%205.%20muudatustega%29.pdf). ⚠ sisu pole loetud.

## 7. Sekundaarsed allikad (kasutatud, kuid mitte ametlikud)
- PIKK-i infopäevade slaidid:
  - [Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf)
  - [Pindala- ja loomatoetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/PINDALA-JA-LOOMATOETUSED-2026.pdf)
  - [Tingimuslikkus 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf)
  - [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf)
  - [Kulli 2024](https://pikk.ee/wp-content/uploads/2024/03/Lilia-Kulli_Tingimuslikkus_21.11.2024s.pdf)
  - [Veetsmann 2024](https://pikk.ee/wp-content/uploads/2024/03/Evely-Veetsmann_e-PRIA_KSM_infopaev_METK_21112024.pdf)
- [METK Hea põllumajandustava](https://metk.agri.ee/sites/default/files/documents/2023-09/Hea%20p%C3%B5llumajandustava.pdf)
- [Riigikontroll 03.07.2026](https://www.riigikontroll.ee/sites/default/files/documents/2026-07/KA_80168_Riigi%20tegevus%20p%C3%B5hjavee%20kaitsmisel_03.07.2026.pdf)
- [AgriConsul 24.05.2026](https://agriconsul.ee/pria-toetuste-taotlemine-2026-mida-taimekasvataja-peab-teadma-enne-15-juunit/)
- Uudisteportaalid: ERR, Läänenigula, Lõunaeestlane, Elfond, Põllumehe Teataja

## Seeme (lisatud 2026-12-11)
- Taimede paljundamise ja sordikaitse seadus (TPSKS), RT I 2005, 70, 540: [RT 2023 redaktsioon](https://www.riigiteataja.ee/public-api/api/v1/akt/127092023005/blob-html), [FAOLEX 2025 koopia](https://faolex.fao.org/docs/pdf/est98586.pdf) ⚠ kehtiv 2026 tekst kontrollimata
- Maaeluministri 21.12.2022 määrus nr 75 (KSM), RT I, 27.03.2025, 7: [tekst](https://www.riigiteataja.ee/public-api/api/v1/akt/127032025007/blob-html)
- PM 24.04.2006 määrus nr 55 (teraviljaseeme): [WIPO koopia](https://www.wipo.int/wipolex/edocs/lexdocs/laws/et/ee/ee044et.pdf) ⚠ ainult 2013 koopia
- PM 24.04.2006 määrus nr 53 (õli- ja kiudtaimede seeme), RT I, 04.04.2025, 10: [tekst](https://www.riigiteataja.ee/public-api/api/v1/akt/104042025010/blob-html)
- RPM 02.12.2025 määrus nr 97 (säilitussordid 2026), RT I, 09.12.2025, 2: [tekst](https://www.riigiteataja.ee/public-api/api/v1/akt/109122025002/blob-html)
- PTA: [seemned](https://pta.agri.ee/pollumehele-ja-maaomanikule/taimekasvatus/seemned), [sordid ja sordileht](https://pta.agri.ee/pollumehele-ja-maaomanikule/taimekasvatus/sordid), [sordiregister](https://portaal.agri.ee/avalik/#/sort), [mahe seeme](https://pta.agri.ee/pollumehele-ja-maaomanikule/mahepollumajandus/seeme-ja-paljundusmaterjal)
- PRIA: [ökokavade AT 2026 (KSM seeme p 3.4.4.4)](https://pria.ee/sites/default/files/2026-05/okokavade-at-2026_1.pdf), [otsetoetuste AT 2026 (TVK kultuurid lk 30–31)](https://pria.ee/sites/default/files/2026-05/otsetoetuste-at-2026_1.pdf)
- Eesti Seemneliit: [sordikaitse](https://seemneliit.ee/sordikaitse/), [talukülvi määrad](https://seemneliit.ee/maarad/), [deklaratsioonivorm](https://seemneliit.ee/deklaratsioonivorm/)
- EL: määrus 2100/94 (sordikaitse), 2018/848 art 53 (mahe-seemne erandid kuni 31.12.2036), [uus seemneõigus – menetluse seis](https://www.europarl.europa.eu/legislative-train/theme-a-european-green-deal/file-revision-of-legislation-on-seeds-plant-and-forest-reproductive-material)

Uuendamisel eelista alati ametlikku allikat (Riigi Teataja, pria.ee, PTA) sekundaarsele.
