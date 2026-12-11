# Põllumehe nõuded – tasuta AI-abiline Eesti põllumehele

See on tasuta tööriist, mis aitab AI-l vastata Eesti põllumehe igapäevastele küsimustele. Teemad on:
- PRIA toetused (otsetoetused, KSM, ÖKO, MAHE jt);
- nõuetele vastavus (HPK ja KM);
- väetamine, nitraadi- ja veekaitse;
- põlluraamat ja e-põlluraamat;
- taimekaitse nõuded;
- tähtajad.

AI vastab lihtsas eesti keeles ja märgib iga vastuse juurde allika ning kuupäeva, mille seisuga info kehtib. Kui annad AI-le oma e-põlluraamatu väljavõtte, pritsimiste nimekirja või külvikorra tabeli, oskab ta **kontrollida**, kus võib olla nõuete rikkumise oht. Näiteks:
- sama toimeaine kasutati kolmandat korda;
- liblikõielisi on alla 15%;
- põlluraamatu kirjest puudub kulunorm.

> **NB! See ei ole PRIA ametlik teenus.** Tegemist on abivahendiga. Ametliku otsuse teeb ainult PRIA ning otsus ja vastutus jäävad taotlejale. Kahtluse korral küsi PRIA-st (maa@pria.ee, +372 737 7660) või nõustajalt (METK, PIKK).

**Seisuga:** 2026-12-10 (iga viitefaili alguses on oma kuupäev)
**Uuendamine:** allikaid kontrollitakse regulaarselt ja muudatused tulevad siia reposse (vt [CHANGELOG](pollumehe-nouded/CHANGELOG.md)).
- **Uuendused jõuavad sinuni ise:** kui sinu AI-l (Claude, ChatGPT) on veebiotsing või veebilehtede lugemine sees, laeb skill enne vastamist uusimad viitefailid otse siit GitHubist. Skilli ennast pole vaja uuesti alla laadida.
- Kui veebiligipääsu pole, kasutab AI sinu alla laaditud versiooni. Siis lae aeg-ajalt uus versioon alla.

**Kõik ametlikud allikad ühel lehel:** [ALLIKAD.md](ALLIKAD.md)

## Mis siin on
| Fail või kaust | Mis see on |
|---|---|
| `pollumehe-nouded/` | Claude'i oskus (skill). Kaustas on `SKILL.md` ja viitefailid `references/` |
| `pollumehe-nouded/references/` | Teadmised teemade kaupa: toetused, nõuetele vastavus, väetamine ja põlluraamat, taimekaitse, kalender, kontrollid, allikad |
| `chatgpt/juhend.md` | Juhised ChatGPT kohandatud GPT jaoks |
| `koond.md` | Kõik ühes failis, sobib iga AI jaoks |
| `UUENDAMINE.md` | Kuidas automaatne uuendaja infot värskena hoiab |

## Kasutamine Claude'is
1. Laadi alla kaust `pollumehe-nouded` ZIP-failina. Kaks võimalust:
   - laadi alla valmis fail `pollumehe-nouded.skill` (see on ZIP), kui see on repo väljalaske (release) juures olemas;
   - või pakkige kaust ise ZIP-iks.
   ZIP-i sees peab olema kaust `pollumehe-nouded`, mille sees on `SKILL.md`.
2. Ava Claude'i seaded ja lisa see ZIP uue oskusena (skill). Menüü nimed võivad aja jooksul muutuda, seega otsi seadetest osa, mis on mõeldud oskuste (skills) lisamiseks.
3. Küsi tavaliselt, näiteks: *"Mitu korda tohin KSM-is sama toimeainet kasutada?"* või *"Mis tähtajad on detsembris?"*

## Kasutamine ChatGPT-s
1. Loo ChatGPT-s uus kohandatud GPT (Custom GPT).
2. Kopeeri faili `chatgpt/juhend.md` sisu GPT juhiste (Instructions) lahtrisse.
3. Lae teadmusfailidena (Knowledge) üles kõik failid kaustast `pollumehe-nouded/references/`. Kui failide arv on piiratud, piisab ühest failist `koond.md`.
4. Soovi korral lülita sisse veebiotsing. Siis saab GPT kontrollida värskeid määrasid ja kuupäevi otse PRIA-st ja Riigi Teatajast.

## Kasutamine mis tahes AI-ga
Ava fail `koond.md`, kopeeri kogu sisu AI vestlusesse ja küsi oma küsimus. Fail sisaldab nii juhiseid kui ka kõiki teadmisi.

## Asukohapõhised piirangud
Kui tahad teada oma põllu täpseid piiranguid, kasuta tasuta tööriista **https://pollupiirangud.ee**. Seal sisestad oma massiivi numbri. Tööriist näitab näiteks:
- veekaitsevööndit;
- taimekaitsevahendi SPe3 puhvrit;
- põhjavee kaitset ja karsti;
- nitraaditundlikku ala.

AI suunab sind sinna ise, kui küsimus puudutab konkreetset põldu.

## Kui leiad vea
Kirjuta Digipõllumehele: **digipollumees@gmail.com**. Lisa, mis on valesti, ja võimalusel link ametlikule allikale.

## Litsents
Sisu on avaldatud litsentsiga **CC BY 4.0**. Võid seda vabalt kasutada, jagada ja muuta, kui viitad allikale ("Digipõllumees, pollumehe-nouded"). Vaata faili [LICENSE](LICENSE). Õigusaktide tekstid ja ametlikud andmed kuuluvad nende väljaandjatele. Viidatud allikad on loetletud failis `references/allikad.md`.

---
Koostanud **Digipõllumees**. Tasuta, reklaamita. Pole seotud PRIA, Regionaal- ja Põllumajandusministeeriumi ega teiste ametiasutustega.
