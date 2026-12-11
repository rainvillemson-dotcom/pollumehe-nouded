# Kontrollid: kasutaja enda andmete nõuetele vastavuse kontroll

Seisuga: 2026-12-10

Seda faili kasuta, kui kasutaja annab oma andmed, näiteks:
- e-põlluraamatu ekspordi (.xls/.csv/.pdf tekst);
- pritsimiste nimekirja;
- külvikorra või kultuuride ajaloo tabeli;
- väetiste nimekirja;
- põldude ja pindade tabeli.

Iga reegel viitab allikale teistes viitefailides. Kui reegel on märgitud ⚠, ütle seda ka tulemuses.

## 0. Üldreeglid kontrollimisel
1. **Ära arva.** Kui mõni väli puudub (toimeaine, pind, kultuur, kuupäev, kogus), märgi tulemuseks "⚠ kontrolli" ja ütle, mis andmed on puudu. Ära täida lünki oletusega.
2. **Küsi ainult seda, millest tulemus sõltub.**
   - Kas taotleb KSM-i?
   - Kas on mahetootja?
   - Kas põld on NTA-l?
   - Kui suur on ettevõtte põllumaa?
3. **Ära arvuta kaugusi ega päri kaardikihte.** Iga vee- või asukohapiiranguga seotud rea juurde kirjuta: "Kontrolli oma massiivi täpsed piirangud: https://pollupiirangud.ee".
   - Kehtib nendele teemadele: veekaitsevöönd, kraav, allikas, kaev, karst, põhjavesi, NTA, SPe3, mittepõllumajandusliku maa keeld.
   - Ütle see üks kord tulemuse lõpus, mitte igal real.
4. **Väljund.** Tee tabel põllu kaupa:

| Põld | Kontroll | Tulemus | Põhjus | Allikas |
|---|---|---|---|---|
| nt 12-3 Kesk | Toimeaine kordus | ❌ rikkumise oht | Protiokonasool 3× 2026 (5.05, 2.06, 20.06) | KSM, taimekaitse.md §6 |

   - Tulemus on üks kolmest: **✅ korras**, **⚠ kontrolli**, **❌ rikkumise oht**.
   - Tabeli järel kirjuta lühike lihtsas keeles kokkuvõte: mida parandada, mis tähtajaks ja millise toetuse risk sellega kaasneb.
   - Lõpus lisa: "Abivahend, mitte PRIA ametlik vastus." (kui seda pole vestluses juba öeldud).
5. **Tabeli lugemine.** Kui tabel on segane (veerud on teadmata), kirjelda, kuidas sa veerge tõlgendasid, ja palu kinnitust ainult siis, kui tõlgendus muudab tulemust.

## 1. Toimeainete ja pritsimiste kontroll
Allikad: taimekaitse.md (§ 1, 2, 4, 6), toetused.md (KSM).

**Samm 1: toote ja toimeaine vastavus.**
- Leia iga toote toimeaine(d) PTA taimekaitsevahendite registrist. Seda saad teha ainult siis, kui sul on veebiligipääs.
  - Registri täpset avaandmete aadressi allikates pole. Otsi PTA veebist (pta.agri.ee). Vt allikad.md § 3.
- Kui veebiligipääsu pole või toodet ei leia, **palu kasutajal anda toimeained** (need on etiketil).
- **Ära kunagi arva toimeainet toote nime järgi.**

**Samm 2: kontrollid põllu ja aasta kaupa.**

| Kontroll | Reegel | Allikas |
|---|---|---|
| Sama toimeaine kordus | KSM: sama keemilise toimeaine (v.a insektitsiid) kasutus samal põllul **kuni 2× kalendriaastas**. Kehtib nisul, rukkil, odral, kaeral, rapsil, maisil, hernel, põldoal ja rohttaimedel. 3. kord = ❌. | [KSM maatriksid 2025](https://www.pria.ee/sites/default/files/2025-06/ksm-toetuse-nouete-hindamismaatriksid.pdf); [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026) |
| Glüfosaat, KSM põhinõue | Glüfosaat on keelatud tärkamisest koristuseni, aiandusmaal ning kesal, haljasväetisel ja vahekultuuril. Väljaspool neid perioode ja alasid KSM-i põhinõue glüfosaati ei keela, kuid etiketi tingimused kehtivad alati. Kui kuupäeva ja kasvufaasi ei saa kindlaks teha, märgi ⚠. | [KSM maatriksid 2025](https://www.pria.ee/sites/default/files/2025-06/ksm-toetuse-nouete-hindamismaatriksid.pdf) |
| Glüfosaat, glüfosaadivaba lisategevus | Kogu põllumajandusmaal ei tohi kogu aasta jooksul olla ühtki glüfosaadi kasutust. Üks kasutus = ❌, lisategevuse toetus kaob 100%. | sama |
| ÖKO ökoala ja MESI ala | Taimekaitsevahendeid ei kasutata terve aasta. ÖKO puhul kehtib see ka puhitud seemnele, kui ökoalale tuleb talivili. | [PRIA ÖKO 2026](https://www.pria.ee/toetused/okoalade-toetus-2026); [PIKK Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf) |
| Toode on lubatud sellele kultuurile, doos ≤ etiketi max, kasutuskorrad ≤ etiketi max | Kontrolli etiketi või registri andmetega, kui need on olemas. Kui neid pole, märgi "⚠ kontrolli etiketti". Seadus doose ei sätesta, need tulevad loast ja etiketilt (TaimKS § 78 lg 1). | [TaimKS, FAOLEX](https://faolex.fao.org/docs/pdf/est111175.pdf) |
| Etiketi asukohapiirang (SPe3, veekaitsevöönd, põhjavesi/karst, NTA, "mitte kasutada mittepõllumajanduslikul maal") | Märgi ⚠ ja lisa pollupiirangud.ee rida. Ise ei arvuta. | taimekaitse.md § 3 |
| Õitsev ala | Kui pritsimine toimus kultuuri õitsemise ajal (nt raps), on see keelatud, välja arvatud siis, kui etikett lubab kasutust õitsemise ja mesilaste lennu ajal. Kui õitsemise aeg pole teada, märgi ⚠. | [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf) |
| Ilm (kui andmed on olemas) | Tuul >4 m/s (kui pritsi juhend ei luba rohkem) või temperatuur >25 °C = ❌. | [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf) |
| Tegija tunnistus | Tegijal ("teostaja") peab olema kehtiv taimekaitsetunnistus. Tunnistus kehtib 5 aastat. Kui kehtivus pole teada, märgi ⚠. | [TaimKS § 78², FAOLEX](https://faolex.fao.org/docs/pdf/est111175.pdf); [PRIA e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf) |
| Pritsi kontroll | Pritsi viimasest tehnilisest kontrollist ei tohi olla möödas üle 3 aasta (käsi- ja seljapritsid on erand). | [TaimKS § 87, FAOLEX](https://faolex.fao.org/docs/pdf/est111175.pdf) |
| Kirje väljad | Kirjes peavad olema toote nimi, kuupäev, kulunorm, pind ja kultuur (§ 78 lg 6) ning e-põlluraamatus ka teostaja. Iga puuduv väli = ❌ (põlluraamatu nõue). | [TaimKS, FAOLEX](https://faolex.fao.org/docs/pdf/est111175.pdf); [PRIA e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf) |
| Kirje tähtaeg | Alates 1.01.2027: kirje 30 päeva jooksul ja ainult elektrooniliselt (⚠ eelnõu). Kehtiv seaduslik tähtaeg ⚠ kontrollimata. PRIA on maininud "10 päeva" reeglit (⚠ alus leidmata). | [TaimKS seletuskiri](https://adr-docs.karlerss.com/x2eLJDrqr3F4Icsea40Nl9hyHFgUhlYU/Seletuskiri_.pdf) |

**KSM-i vähendused, mida kokkuvõttes nimetada (2025 maatriks):**
- glüfosaat ja toimeaine kordus: kuni 50%;
- KM 7–8 baasnõue: kuni 30%.

## 2. Külvikorra kontroll
Allikad: nouetele-vastavus.md (HPK 1, 6, 7), toetused.md (KSM).

Vaja on peakultuure põllu kaupa vähemalt 4 aasta kohta (KSM-i jada loetakse alates 2023), põllu pinda ning teavet, kas ettevõte taotleb KSM-i või on mahe.

| Kontroll | Reegel | Allikas |
|---|---|---|
| HPK 7 – sama peakultuur | Sama peakultuur samal põllul **kuni 3 aastat järjest**. 4. aasta = ❌. | [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf) |
| HPK 7 – 50% vahetus | **≥50% põllumaast** peab peakultuur erinema eelmise aasta omast. Arvuta pindade summa. | sama |
| HPK 7 – vabastused | Vabastatud on ≤10 ha põllumaaga ettevõte ja mahetunnustatud ettevõte. EL-i ≤30 ha kontrollivabastus on Eestis ⚠ kontrollimata, seega ära seda kasuta. Mahe ja HPK 7: ⚠ allikad lahknevad (MAHE 2026 leht ütleb, et mahetootja peab üle 10 ha täitma). | [Kulli 2024](https://pikk.ee/wp-content/uploads/2024/03/Lilia-Kulli_Tingimuslikkus_21.11.2024s.pdf); [Reg. 2025/2649](https://boe.es/doue/2025/2649/L00001-00038.pdf); [PRIA MAHE 2026](https://pria.ee/toetused/mahepollumajandusliku-taimekasvatuse-toetus-ja-mahepollumajandusliku-loomakasvatuse-toetus-2026) |
| KSM – külvikorra baas | Sama peakultuur kuni 3 aastat ja mitte 2 aastat järjest ≥50% pinnal. ≤10 ha on vabastatud. 2026. aastast kehtib ka mahetootjale. | [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026) |
| KSM – teravili | Teravili kuni 3 aastat järjest. Mais, tatar ja sorgo katkestavad jada. | sama |
| KSM – ristõielised | Ristõielised (sh raps) ei tohi tulla samale põllule tagasi 3 aasta jooksul. | sama |
| KSM – liblikõielised | **≥15% põllumaast** liblikõielisi, puhtalt või segus (mahetootjal 20%). Arvuta osakaal. | sama |
| KSM – sertifitseeritud seeme | **≥15% teravilja külvipinnast** (arvesse lähevad sügis 2025 ja kevad 2026). Sildid peavad olema alles. Kui andmeid pole, märgi ⚠. | sama; [PIKK Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf) |
| HPK 6 – talvine taimkate | **≥50% põllu- ja püsikultuuride maast** on taimkatte all 1.11–31.03. Kõrs loeb, püsirohumaa ei loe. Kui ≥50% maast on köögivili, kartul vms, piisab 30%-st. NTA-l on nõue ≥30% (millest 1/3 võib olla kõrs) – lisa pollupiirangud.ee rida. | [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf); [METK](https://metk.agri.ee/sites/default/files/documents/2023-09/Hea%20p%C3%B5llumajandustava.pdf) |
| HPK 1 – rohumaa vanus | Rohumaa muutub püsirohumaaks pärast **7 järjestikust aastat** (8. aastal muutub P-st PR-iks). Enne 2026. aastat PR-iks saanud maa jääb PR-iks. Märgi ⚠, kui rohumaa on 6–7 aastat vana ja kasutaja plaanib selle säilitada (otsus enne PR-iks muutumist). | [PRIA AT 2026](https://www.pria.ee/sites/default/files/2026-04/otsetoetuste-at-2026_0.pdf) |
| HPK 9 / turvas | Natura alal asuvat tundlikku püsirohumaad ei künta. Turvasmulda (≥65%) künnab või äestab kuni kord 3 aasta jooksul. Andmete puudumisel ⚠. | [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf) |

## 3. Väetamise kontroll
Allikas: vaetamine-polluraamat.md. ⚠ Numbrid on 2019. aasta FAOLEX-i koopiatest. Ütle kasutajale, et need tuleb Riigi Teatajast üle kontrollida.

| Kontroll | Reegel | Allikas |
|---|---|---|
| Sõnniku N | **≤170 kg N/ha aastas** (sh karjatamine). Arvuta põllu kaupa. | [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf) |
| Sõnniku P | **≤25 kg P/ha aastas**, 5 aasta keskmisena. Kui 5 aasta andmeid pole, märgi ⚠. | sama |
| Kultuuri N-maksimum | Võrdle kultuuri ja kavandatud saagi N-kogust määruse nr 45 Lisa 1 tabeliga (vaetamine-polluraamat.md). Kui kultuur tabelis puudub (nt raps), märgi "⚠ väärtus pole failis – vt määrus nr 45 Lisa 1". | [FAOLEX nr 45](https://faolex.fao.org/docs/pdf/est206042.pdf) |
| Mineraalse N jagamine | >100 kg/ha mineraalset N **ühe andmisega** = ❌. Peab olema jagatud mitmeks andmiseks (nr 45 § 9 lg 4). | sama |
| Keeluajad | Mineraalne N 15.10–20.03 (⚠ allikad lahknevad: üldine või ainult NTA). Vedelsõnnik 1.11–20.03. Vedelsõnniku paisklaotamine 20.09–20.03. Tahe sõnnik 1.12–20.03 (kasvava kultuuriga põllule 1.–30.11 lubatud, kui see viiakse mulda 24 h jooksul). 5–10% nõlval pinnale laotamine 1.10–20.03. | [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf) |
| Mullaolud | Külmunud, lumega kaetud, üleujutatud või liigniiske muld = keelatud. Kui andmetes on kuupäev talvel, märgi ⚠ ja küsi mulla seisundit. | sama |
| Nõlv >10% | Väetamine on keelatud (⚠ allikad lahknevad: igasugune väetis või ainult mineraalne P). | sama; [PIKK 2025](https://teabesalv.pikk.ee/wp-content/uploads/2025/05/Tingimuslikkus-2025.pdf) |
| NTA ja kaitsmata põhjavesi/karst | Mineraalset N **≤120 kg/ha aastas**. Talivilja ja mitmeniitelise rohumaa puhul ≤80 kg/ha korraga. KSM-i taotlejale kehtib sama 120 kg/ha piir kaitsmata põhjaveega ja karstialal. Kui pole teada, kas põld on NTA-l, märgi ⚠ ja lisa pollupiirangud.ee rida. | [METK](https://metk.agri.ee/sites/default/files/documents/2023-09/Hea%20p%C3%B5llumajandustava.pdf); [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026) |
| Väetamisplaan | Kohustuslik, kui N-väetist kasutatakse **≥50 ha** haritaval maal. Koostatakse igal aastal enne külvi, põllu kaupa, ja säilitatakse 10 aastat. Kui plaani pole = ❌. | [FAOLEX nr 59](https://faolex.fao.org/docs/pdf/est206033.pdf) |
| KSM-i mullaproovid | Proovid peavad olema laboris 1.12-ks. ⚠ allikad lahknevad: 1 proov ≤3 ha kohta (PIKK) või 1 proov 5 ha kohta (PRIA KSM leht). Orgaanilise C proov ≥1 iga 20 ha kohta. Üle 10 ha võtab proove koolitatud proovivõtja. Näita mõlema reegli järgi vajalikku proovide arvu. | [PIKK Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf); [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026) |
| P-erand | P-erandi kasutamisel peab olema proov viimase 5 aasta jooksul, 1 proov 5 ha kohta, akrediteeritud laborist. | [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf) |
| KSM-i N-bilanss | 2026. aastal on nõutav tali- ja suinisu põldudel 1.12-ks. Eelduseks on sisestatud tegelik saak. | [PRIA KSM 2026](https://www.pria.ee/toetused/keskkonnasobraliku-majandamise-toetus-2026) |
| Veekaitsevöönd, allikad, aunad | Veekaitsevööndis ja 10 m raadiuses allikast või karstilehtrist väetada ei tohi. Aun peab olema ≥50 m kaugusel veekogust või kaevust. Ise ei arvuta – lisa pollupiirangud.ee rida. | vaetamine-polluraamat.md § 3 |

## 4. Põlluraamatu täielikkuse kontroll
Allikad: vaetamine-polluraamat.md § 1, taimekaitse.md § 2.

| Kontroll | Reegel | Allikas |
|---|---|---|
| Kohustuslikud andmed | Põlluraamatus peavad olema: pidaja, põllu ID, pind, kultuur ja sort, tööde kuupäevad, väetise liik, kogus, toitainesisaldus ja aeg, taimekaitse andmed, kavandatud ja tegelik saak, sõnnikuaun, karjatamine, kuivenduse hooldus (kui need on asjakohased). | [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf) |
| Taimekaitse kirje | Toode, kuupäev, kulunorm, pind, kultuur, teostaja. | [TaimKS, FAOLEX](https://faolex.fao.org/docs/pdf/est111175.pdf); [PRIA e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf) |
| Tegelik saak | KSM-i N-bilansi jaoks tuleb sisestada tegelik saak. Puudub = ❌ (KSM). | [PIKK Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf) |
| Elektrooniline vorm | KSM-i taotlejal peab olema e-PRIA või **liidestatud** tarkvara. Ainult failide eksport ei ole liidestus. Muudel tootjatel on paber lubatud. | [PIKK Toetused 2026](https://www.pikk.ee/wp-content/uploads/2026/04/TOETUSED-2026.pdf) |
| Lukustus 9.02 | Hooaja andmeid saab sisestada ja muuta järgmise aasta **9. veebruarini**. 2026. aasta hooajal on see 9.02.2027. Kui kirjed puuduvad ja tähtaeg on lähedal, märgi ⚠ koos kuupäevaga. | [PRIA e-PR juhend](https://www.pria.ee/sites/default/files/2026-03/juhend_epr_24032026.pdf) |
| 10 päeva reegel | PRIA (2024) nimetas kirjete tegemiseks 10 päeva. ⚠ kontrollimata: õiguslik alus pole leitud. Näita hilinenud kirjeid kujul "⚠ kontrolli", mitte ❌. | [Veetsmann 2024](https://pikk.ee/wp-content/uploads/2024/03/Evely-Veetsmann_e-PRIA_KSM_infopaev_METK_21112024.pdf) |
| Säilitamine | Põlluraamatut ja väetamisplaani tuleb säilitada 10 aastat. Soovita andmed igal aastal enne 9.02 eksportida. | [Riisenberg 2023](https://www.pikk.ee/wp-content/uploads/2023/10/Ann-Riisenberg_2.pdf); [FAOLEX nr 59](https://faolex.fao.org/docs/pdf/est206033.pdf) |
| KSM-i vähendus | Põlluraamatu rikkumine võib vähendada KSM-i kuni 4% iga rikkumise kohta (2025 maatriks). | [KSM maatriksid 2025](https://www.pria.ee/sites/default/files/2025-06/ksm-toetuse-nouete-hindamismaatriksid.pdf) |

## 5. Kokkuvõtte näidis
> **Mida parandada:**
> 1. Põld 12-3: protiokonasooli kasutati kolm korda. KSM-is on lubatud kuni 2 korda aastas, nii et järgmisel aastal vaheta toimeainet. Kui see juhtus selle aasta kohustuse ajal, võib KSM-i toetust vähendada kuni 50%. (Allikas: PRIA KSM hindamismaatriksid 2025, seisuga 2026-12-10)
> 2. Kolmel pritsimisel puudub kulunorm. Lisa see e-põlluraamatusse enne 9.02.2027.
> 3. Põld 7-1 asub kraavi ääres. Kontrolli oma massiivi täpsed piirangud: https://pollupiirangud.ee
>
> Abivahend, mitte PRIA ametlik vastus. Otsus ja vastutus on taotlejal.
