# Insurer_G — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 58.1% (314,221 od 541,292 ponuda) |
| Srednja cena | €84.51 |
| Medijana cene | €70.35 |
| Raspon cena | €12.48 – €646.48 |
| Pozicija na trzistu | -11.42% ispod trzisnog proseka |
| Fransiza (medijana) | €0.00 |
| Strategija | Najjeftiniji osiguravac po medianoj ceni — budget igrac za mlade vozace sa MTPL fokusnom, nulta fransiza, konzervativna gornja granica rizika. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_G ima **najnizu medijalnu cenu na trzistu: €70.35**, ispred Insurer_A (€67.80 srednja ali median €67.80 — ali Insurer_A ima izrazeno skuplju srednju vrednost). Standardna devijacija od €51.65 je **NAJNIZA na trzistu** — distribucija je izuzetno kompaktna i predvidljiva.

Maksimalna cena od **€646.48 je apsolutni minimum gornje granice na trzistu** — niko nije konzervativniji od Insurer_G u odbijanju visokorizicnih profila. Ovo kombinovano sa niskom std devijacijom (€51.65) govori o ekstremno homogenoj klijenteli: Insurer_G prihvata samo profila sa sličnom (niskom) razinom rizika.

Razlika izmedju srednje (€84.51) i medijane (€70.35) iznosi ~€14 — relativno mala, sto dodatno potvrdjuje kompaktnost distribucije.

![Distribucija cena](../figures/insurer_g/01_price_distribution.png)

### Pozicija na trzistu

Insurer_G je konzistentno ispod trzisnog proseka sa prosecnom devijacijom od **-11.42%** i medijalnom od **-12.81%**. Ove vrednosti su konzistentno negativne i ujednacene — Insurer_G je sistematski jeftiniji za sve tipove klijenata koje prihvata.

Kombinacija: najniza medijana cene + najniza std devijacija + najniza maksimalna cena = Insurer_G je specijalizovan budget osiguravac koji prihvata uzu ali homogenu grupu niskorizicnih profila.

![Pozicija na trzistu](../figures/insurer_g/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_G | Trzisni prosek |
|---|---|---|
| **MTPL** | **40.6%** | 25.7% |
| Casco | 30.1% | 30.3% |
| Limited casco | 29.2% | 44.0% |

**Ovo je dramaticna razlika od trzisnog proseka.** Insurer_G ima:
- **MTPL: 40.6%** — gotovo duplo veci udeo od trzisnog proseka (25.7%)
- **Limited casco: 29.2%** — daleko ispod proseka (44.0%), za 15 procentnih poena manje

Insurer_G je jasno **MTPL specijalist** — privlaci klijente koji kupuju samo obavezno minimalno osiguranje. Ovi klijenti su tipicno najcenovno osetljiviji i traze najnizu moguce premiju. Insurer_G im daje upravo to.

Visok kasko udeo (30.1%, jednak proseku) moze izgledati neocekivano, ali to su vercovatno profili sa jeftinim starim vozilima gde je i kasko cena niska.

![Tip pokrivenosti](../figures/insurer_g/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_G | Trzisni prosek |
|---|---|---|
| 18-25 | 34.2% | ~32% |
| **26-35** | **32.3%** | ~27% |
| 36-45 | 13.5% | ~16% |
| 46-55 | 9.8% | — |
| 56-65 | 6.4% | — |
| 65+ | 3.8% | — |

Insurer_G ima **66.5% klijenata mladjih od 35 godina** — daleko iznad trzisnog proseka. Kombinacija:
- 18-25: 34.2% (iznad proseka ~32%)
- 26-35: 32.3% (**5+ pp iznad proseka ~27%**)

Insurer_G je jasno orijentisan ka mladim vozacima, posebno grupi 26-35 koja je natprosecno zastupljena. Istovremeno, grupe 36-55 su ispod proseka.

Ovo je potpuno konzistentno sa MTPL fokusom: mladi vozaci koji kupuju samo obavezno osiguranje traze najnizu cenu, a Insurer_G im to nudi.

Stariji vozaci (36+) manje su zastupljeni verovatno jer preferiraju kasko ili limited_casco sa vise pokrivenosti, a Insurer_G nije optimizovan za taj segment.

![Starosni profil kupaca](../figures/insurer_g/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_G primenjuje popust od **-2.554 EUR po godini bez stete** — ispod trzisnog proseka (~-3 EUR/godini). Slab bonus-malus sistem je konzistentan sa MTPL/budget strategijom: klijenti traze niske cene, a ne agresivne loyalitety programe. Razlika izmedju "dobrog" i "loseg" vozaca je manja kod Insurer_G.

![Bezstetetne godine vs cena](../figures/insurer_g/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_G naplacuje **+0.702 EUR na svakih 1,000 EUR vrednosti vozila** — umeren efekat, nesto iznad Insurer_D (+0.559) ali ispod proseka. Relativno slab efekat vrednosti vozila konzistentan je sa MTPL fokusom — MTPL premija ne zavisi direktno od vrednosti vozila (to je odgovornost prema treCem licu, ne zastita sopstvenog vozila).

![Vrednost vozila vs cena](../figures/insurer_g/05_vehicle_value_vs_price.png)

### Starost vozila

Standardni efekti — starija, jeftinija vozila nose nize premije.

![Starost vozila vs cena](../figures/insurer_g/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Pozitivna korelacija sa kriminalitetom, posebno relevantna za kasko deo portfolija.

![Kriminalitet vs cena](../figures/insurer_g/09_crime_vs_price.png)

### Urbana kategorija

Mladi vozaci su cesTo u urbanim podrucjima. Insurer_G sa visokim udelom mladih mozda ima viSe urbanog portfolija.

![Urbana kategorija](../figures/insurer_g/10_urban_category.png)

### Tip goriva

Mladi vozaci cesto voze starija vozila sa benzinskim ili dizel motorima. Elektricna i hibridna vozila su manje zastupljena.

![Tip goriva](../figures/insurer_g/11_fuel_type.png)

---

## 4. Fransiza

Insurer_G ima srednju fransizu od **€120.61** i medijanu od **€0.00**. Ovo je zanimljiva kombinacija: medijana je nulta ali srednja vrednost je €120.61 — veca od fransize Insurer_D (€0.67 srednja) i Insurer_F (€4.14 srednja).

Ovo znaci da vecina klijenata (medijana €0) ima nultu fransizu, ali postoji znacajan broj klijenata sa visokom franSizom koji znacajno dize srednju vrednost. Dakle, Insurer_G ima bimodalnu distribuciju fransize: ili nulta ili visoka.

Nulta fransiza za MTPL klijente je nacin da se privuce klijent koji ne zeli nikakve komplikacije — place premiju i to je to, nema sopstvenog ucesca.

![Fransiza](../figures/insurer_g/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_G je "budget specialist" sa jedinstvenim profilom:
- **Cena**: -11.42% ispod proseka — znacajno jeftiniji
- **MTPL**: 40.6% — duplo visi udeo od proseka
- **Limited casco**: 29.2% — daleko ispod proseka (44%)
- **Maks. cena**: €646.48 — NAJNIZA na trzistu
- **Std devijacija**: €51.65 — NAJNIZA na trzistu
- **Mladi vozaci**: 66.5% ispod 35 godina

![Poredenje sa konkurentima](../figures/insurer_g/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_G je specijalizovani budget igrac za mlade vozace sa minimalnom pokrivenoscu. Sa 58.1% pokrivenoscu trzista i najagresnijim MTPL fokusom (40.6%), jasno targetira segment koji trazi najjeftiniju mogucu premiju, najcesce mladi vozaci koji kupuju obavezno osiguranje. Najniza std devijacija (€51.65) i najniza gornja granica (€646) su posledica stroge selekcije — prihvata samo niskorizicne profile.

### Zasto biraju te korisnike?

Insurer_G privlaci mlade vozace (66.5% ispod 35) niskom cenom za MTPL. Ova demografija je osetljiva na cenu i cesto trazi samo zakonski minimum. Stroga selekcija (gornja granica €646) znaci da ne prihvata visokorizicne profila cak ni kada su mladi — filtrira mlDe vozace sa losim rejtingom u korist mladih sa cisto vozackom istorijom.

### Zasto su cene takve?

Niske cene su moguce kroz kombinaciju: (1) MTPL ima nizi rizik od kasko (nema sopstvene stete); (2) stroga selekcija niskorizicnih profila smanjuje ocekivane isplate; (3) kompaktna klijentela (std €51.65) znaci predvidljiv riziko-portfolio. Nulta fransiza medijana je moguca jer MTPL klijenti retko prijavljuju stete sopstvenim osiguravacima.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — MTPL dominantno odredjuje niske bazne cene
2. **Starost vozaca** — mladi vozaci imaju vise cene ali Insurer_G ih prihvata
3. **Bezstetetne godine** (-2.554 EUR/godini) — slab faktor
4. **Vrednost vozila** (+0.702 EUR/1,000 EUR) — umerena osetljivost
5. **Lokacija** — standardni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Najniza medijana cene (€70.35) na trzistu; Najkompaktnija distribucija (std €51.65) — visoka predvidljivost; MTPL specijalizacija za cenovne osetljive klijente; Nulta fransiza medijana za vecinu klijenata |
| **Slabosti** | Najniza gornja granica (€646) — propusta profitabilne rizicne profile; Visok udeo mladih vozaca = visok inherentni rizik steta; Mala diversifikacija — ranjiv na promene u MTPL regulaciji ili cenama |

---
*Analiza zasnovana na 314,221 ponuda iz block1_train skupa podataka.*
