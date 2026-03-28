# Insurer_J — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 56.5% (306,099 od 541,292 ponuda) |
| Srednja cena | €104.65 |
| Medijana cene | €82.20 |
| Raspon cena | €16.03 – €1,451.77 |
| Pozicija na trzistu | +11.05% iznad trzisnog proseka |
| Fransiza (medijana) | €150.00 |
| Strategija | Premium kasko specijalist za zrele, bogate klijente — najvisi kasko udeo i najzreliji starosni profil na trzistu, najjaci efekat vrednosti vozila, cilja vlasnike skupih vozila sa potpunom pokrivenoscu. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_J ima razliku izmedju srednje vrednosti (€104.65) i medijane (€82.20) od ~€22.4 — umeren desni rep. Standardna devijacija od €74.23 je umerena. Maksimalna cena od **€1,451.77** je visoka, sto govori da Insurer_J prihvata skuplja vozila i visokorizicne kasko profile.

Medijana od €82.20 je cetvrta najniza na trzistu — iznenadujuce nisko za osiguravaca koji je +11% iznad proseka. Ali ovo se objasnjava: Insurer_J je skuplji zato sto servisi skuplja vozila (pa je apsolutna cena visa), ali relativno odstupanje od proseka je +11% konzistentno kroz distribuciju.

Visoka maksimalna cena (€1,451.77) je konzistentna sa kasko profilom: skuplja vozila nose skuplje kasko premije.

![Distribucija cena](../figures/insurer_j/01_price_distribution.png)

### Pozicija na trzistu

Insurer_J je konzistentno iznad trzisnog proseka sa prosecnom devijacijom od **+11.05%** i medijalnom od **+6.30%**. Razlika izmedju prosecne (+11.05%) i medijalne (+6.30%) devijacije je znacajna — Insurer_J je relativno blizak proseku za vecinu klijenata, ali znacajno skuplji za visokorizicne/skuplja vozila.

Ovo je ocekivano za premium kasko osiguravaca: standardni profili su blizu trzista, ali skuplja vozila (koja Insurer_J agresivno ceni) su skupa.

![Pozicija na trzistu](../figures/insurer_j/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_J | Trzisni prosek |
|---|---|---|
| Limited casco | 45.1% | 44.0% |
| **Casco** | **39.5%** | 30.3% |
| **MTPL** | **15.5%** | 25.7% |

**Insurer_J ima NAJVISIH kasko udeo na trzistu (39.5%)** — za 9.2 pp iznad trzisnog proseka. Istovremeno, ima **NAJNIZI MTPL udeo (15.5%)** — za 10.2 pp ispod proseka.

Ovo je neambiguozan signal: Insurer_J je **kasko specijalist**. Klijenti Insurer_J kupuju kompletnu zaStitu za svoja (cesto skuplja) vozila. MTPL klijenti (koji traze minimalnu zaStitu) su gotovo odsutni iz portfolija.

Visok limited_casco (45.1%) je blizu trzisnog proseka, ali kasko (39.5%) je dominantni diferencijer. Kombinovano, 84.6% klijenata Insurer_J ima kasko ili limited_casco — samo 15.5% ima samo MTPL.

![Tip pokrivenosti](../figures/insurer_j/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_J | Trzisni prosek |
|---|---|---|
| **18-25** | **22.1%** | ~32% |
| 26-35 | 23.8% | ~27% |
| **36-45** | **20.7%** | ~16% |
| **46-55** | **15.8%** | — |
| **56-65** | **10.6%** | — |
| **65+** | **6.9%** | — |

**Insurer_J ima NAJZRELIJI starosni profil na trzistu** zajedno sa Insurer_I:
- 18-25: samo 22.1% (vs ~32% prosek) — dramaticno ispod
- 26-35: 23.8% (vs ~27% prosek) — ispod proseka
- 36-45, 46-55, 56-65, 65+: sve ZNACAJNO iznad proseka
- **65+: 6.9%** — jedni od retkih koji imaju znacajno ucesce starijih od 65 godina

Kombinovano, klijenti 36+ cine skoro 54.0% portfolija Insurer_J — daleko iznad trzisnog proseka.

Stariji, iskusniji vozaci:
- Imaju skuplja vozila (viSi prihodi, kupuju bolje automobile)
- Kupuju kasko (brinu o svom vozilu)
- Imaju dugacku vozacku istoriju
- Manje menjaju osiguravaca

Ovo je direktna veza: stariji → skuplje vozilo → kasko → Insurer_J.

![Starosni profil kupaca](../figures/insurer_j/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_J primenjuje popust od **-3.305 EUR po godini bez stete** — iznad trzisnog proseka (~-3 EUR/godini), ali umeren. Nagradivanje dobre vozacke istorije konzistentno je sa zrelim, iskusnim klijentima koji imaju dugacke bezstetetne istorije.

![Bezstetetne godine vs cena](../figures/insurer_j/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_J naplacuje **+1.481 EUR na svakih 1,000 EUR vrednosti vozila** — **NAJJACI efekat vrednosti vozila na trzistu**, daleko iznad proseka i daleko iznad drugog na listi (Insurer_H sa +1.012).

Razlika izmedju vozila od €10,000 i €50,000 iznosi **~€59 godisnje** — znacajno. Ovo je kljucni faktor koji objasnjava zasto je Insurer_J skuplji od proseka: servisira vlasnike skupih vozila i naplacuje vrednost vozila agresivno.

Ovo je fundamentalni poslovni model Insurer_J: kasko za skuplja vozila, gde je vrednost vozila najvazniji faktor rizika (skuplje vozilo = skuplja totalna steta).

![Vrednost vozila vs cena](../figures/insurer_j/05_vehicle_value_vs_price.png)

### Starost vozila

Vlasnici skupih novih vozila imaju visu kasko premiju. Starija vozila (i sa nizom vrednoscu) imaju nize premije — efekat direktno vezan za vrednost vozila.

![Starost vozila vs cena](../figures/insurer_j/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Vlasnici skupih vozila su cesto u bogatijim urbanim i suburbanijim podrucjima. Kriminalitet (posebno kradja automobila) je relevantniji za skuplja vozila.

![Kriminalitet vs cena](../figures/insurer_j/09_crime_vs_price.png)

### Urbana kategorija

Zreliji, bogatiji klijenti mogu biti i urbani i suburbani — specificna geografska distribucija zavisi od podataka.

![Urbana kategorija](../figures/insurer_j/10_urban_category.png)

### Tip goriva

Vlasnici skupih vozila cesto voze premijum gorivo, hibride ili elektricna vozila. Insurer_J sa jakim efekatom vrednosti vozila naplacuje skuplja vozila agresivno bez obzira na tip goriva.

![Tip goriva](../figures/insurer_j/11_fuel_type.png)

---

## 4. Fransiza

Insurer_J ima srednju fransizu od **€119.62** i medijanu od **€150.00** — ista medijana kao Insurer_A i Insurer_B. Ovo je standardna trzisna fransiza.

Za kasko klijenta sa skupim vozilom, fransiza od €150 je relativno mala u poredjenju sa vrednoscu vozila. Ovo je konzistentno sa premijum pozicijom — klijent placa visu premiju, dobija kasko pokrivenost, a franSiza je simbolicna u kontekstu vrednosti vozila od €30,000+.

![Fransiza](../figures/insurer_j/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_J se jasno diferencira kao premium kasko specialist:
- **Kasko udeo**: 39.5% — NAJVISIH na trzistu
- **MTPL udeo**: 15.5% — NAJNIZI na trzistu
- **Vrednost vozila efekat**: +1.481 — NAJJACI na trzistu
- **Starosni profil**: najzreliji zajedno sa Insurer_I
- **Cena**: +11.05% iznad proseka — opravdano skuplja za skuplja vozila
- **Maks. cena**: €1,451.77 — visoka gornja granica za skuplja vozila

![Poredenje sa konkurentima](../figures/insurer_j/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_J je jasno definisan premium kasko osiguravac za zrele, imucne klijente sa skupim vozilima. Sa 56.5% pokrivenoscu, dominantnim kasko profilom (39.5% — najvisi na trzistu), najzrelijim demografskim profilom i najjacim efektom vrednosti vozila (+1.481), Insurer_J je logicni izbor za klijenta koji vozi skupo vozilo i zeli kompletnu zaStitu. Cene su +11% iznad proseka sto je direktna posledica servisiranja skupljeg voznog parka.

### Zasto biraju te korisnike?

Insurer_J privlaci vlasnike skupih vozila (visok vrednosni efekat), starije vozace (22.1% ispod 25 vs 32% prosek), i klijente koji kupuju kasko (39.5%). Logika selekcije: skuplje vozilo + stariji vozac + kasko = profitabilni klijent koji placa visu premiju ali ima razumno nizak rizik steta (iskusan vozac). MTPL klijenti su prakticki iskljuceni (15.5%) — ne targetiraju cenovne osetljive segmente.

### Zasto su cene takve?

Insurer_J je skupljiji (+11%) zbog aktuarskog opravdanja: skuplja vozila generisu skuplje isplate pri stetama. Najjaci efekat vrednosti vozila (+1.481 EUR/1,000 EUR) direktno se prevodi u visu premiju za skuplja vozila. Ovo nije precenjenost vec fair pricing za rizik koji preuzima.

### Kljucni faktori cena (rangirani)

1. **Vrednost vozila** (+1.481 EUR/1,000 EUR) — DOMINANTAN, najjaci na trzistu
2. **Tip pokrivenosti** — kasko dominira, gotovo bez MTPL
3. **Starost vozaca** — zreliji vozaci imaju bolju cenu
4. **Bezstetetne godine** (-3.305 EUR/godini) — umeren bonus-malus
5. **Lokacija/kriminalitet** — relevantan za skuplja vozila

### Snage i slabosti

| | |
|---|---|
| **Snage** | Jasan fokus na premium kasko segmentu; Najjaci efekat vrednosti vozila (+1.481) — pravicno naplacuje rizik skupih vozila; Najzreliji portfolio = nizak inherentni rizik steta; Visoka maksimalna cena (€1,451) — prihvata skuplja vozila |
| **Slabosti** | +11.05% skuplje od proseka — ugroznIna ako kasko klijenti pocnu vise uporedjivati cene; Uzak fokus (56.5% trzista) — propusta MTPL i budget segment; Ranjiv na ekonomske krizE koje smanjuju broj skupih automobila |

---
*Analiza zasnovana na 306,099 ponuda iz block1_train skupa podataka.*
