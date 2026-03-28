# Insurer_B — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 80.5% (435,759 od 541,292 ponuda) |
| Srednja cena | €99.78 |
| Medijana cene | €76.34 |
| Raspon cena | €15.75 – €1,252.46 |
| Pozicija na trzistu | -1.69% ispod trzisnog proseka |
| Fransiza (medijana) | €150.00 |
| Strategija | Glavni trzisni igrac sa cenama bliskima trzisnom proseku — siru pokrivenost od vecine konkurenata, sa umenom ali konzistentnom cenovnom osetljivoscu na kljucne faktore rizika. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_B pokazuje umerenije iskrivljenje udesno od Insurer_A. Razlika izmedju srednje vrednosti (€99.78) i medijane (€76.34) iznosi ~€23, sto je manje od razlike kod Insurer_A (€29). Standardna devijacija od €75.55 je znatno niza od Insurer_A (€115.55), sto znaci kompaktniju, predvidljiviju distribuciju cena.

Maksimalna cena od €1,252.46 je visoka, ali daleko ispod Insurer_A (€4,370). To govori da Insurer_B postavlja gornju granicu — ne prihvata najekstremniji rizik po bilo kojoj ceni, za razliku od Insurer_A. Ovo je disciplinovaniji pristup preuzimanju rizika.

Za klijente koji traze predvidljive cene i ne zele iznenadenja, Insurer_B nudi povoljniji odnos srednja/medijana cene nego Insurer_A.

![Distribucija cena](../figures/insurer_b/01_price_distribution.png)

### Pozicija na trzistu

Insurer_B je cenovno veoma blizak trzisnom proseku sa prosecnom devijacijom od **-1.69%** i medijalnom od **-3.11%**. Obe vrednosti su blago negativne ali prakticno neutralne — Insurer_B je u sustini "referentni" osiguravac koji se ponasa u skladu sa trzisnim ocekivanjima.

Mala razlika izmedju prosecnog (-1.69%) i medijalnog (-3.11%) odstupanja ukazuje da je distribucija devijacije blago pozitivno iskrivljena — tj. Insurer_B je malo skuplji za kompleksne/rizicne profile ali jeftin za vecinu standardnih klijenata.

Ova neutralna pozicija je strateska: Insurer_B nije ni "jeftino resenje" ni "premium ponuda", vec siguran, pouzdan izbor za prosecnog klijenta.

![Pozicija na trzistu](../figures/insurer_b/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_B | Trzisni prosek |
|---|---|---|
| Limited casco | 42.8% | 44.0% |
| Casco | 32.3% | 30.3% |
| MTPL | 24.8% | 25.7% |

Insurer_B ima blago povecano ucesce kasko pokrivenosti (32.3% vs 30.3% trzisni prosek) i nesto nize ucesce MTPL (24.8% vs 25.7%). Ovo sugerise da Insurer_B privlaci vise klijenata koji zele kompletnu zastitu — blago sklonost ka kasco segmentu koji je profitabilniji po polici.

Razlike su male ali konzistentne. Insurer_B nije ekskluzivni kasco igrač ali je nesto vise orijentisan ka kompletnoj pokrivenosti nego ka samo obaveznom osiguranju.

![Tip pokrivenosti](../figures/insurer_b/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_B | Trzisni prosek |
|---|---|---|
| 18-25 | 30.5% | ~32% |
| 26-35 | 27.4% | ~27% |
| 36-45 | 16.2% | ~16% |
| 46-55 | 12.2% | — |
| 56-65 | 8.5% | — |
| 65+ | 5.3% | — |

Insurer_B ima nesto nize ucesce najmlaDih vozaca (30.5% vs ~32% prosek) i prakticki identicnu distribuciju za ostale starosne grupe. Blago nizak udeo 18-25 govori da Insurer_B nije toliko agresivan u privlacenju najmladih (najrizicnijih) vozaca kao Insurer_A, ali i dalje ima znacajno prisustvo u toj grupi.

Umerena starosna distribucija, bliska trzisnom proseku, konzistentna je sa neutralnom cenovnom pozicijom.

![Starosni profil kupaca](../figures/insurer_b/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_B primenjuje popust od **-3.519 EUR po godini bez stete** — natprosecna osetljivost (trzisni prosek ~-3 EUR/godini). Ovo je jedan od jacih bonus-malus sistema na trzistu, bolji od Insurer_A (-2.37) i slican Insurer_E (-3.64).

Jaka osetljivost na bezstetetne godine znaci da Insurer_B aktivno nagradjuje klijente sa dobrom vozackom istorijom. Klijent sa 10 godina bez stete plati ~€35 manje godisnje u odnosu na pocetnika, samo po ovom faktoru — sto je znacajna razlika.

Ova strategija privlaci "dobrog vozaca" segmenta koji je profitabilniji jer napravi manje steta nego sto statisticki treba da plati prema premiji.

![Bezstetetne godine vs cena](../figures/insurer_b/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_B naplacuje **+0.735 EUR na svakih 1,000 EUR vrednosti vozila** — umeren efekat, ispod trzisnog proseka. Razlika izmedju vozila od €10,000 i €50,000 prevodi se u povecanje od ~€29 godisnje.

Niza osetljivost na vrednost vozila od Insurer_A i Insurer_C moze biti strateska odluka: Insurer_B ne kaze zelimo skuplja vozila, ali ih ni ne nagradjuje popustom. Relativno neutralan pristup vrednosti vozila kao faktoru rizika.

![Vrednost vozila vs cena](../figures/insurer_b/05_vehicle_value_vs_price.png)

### Starost vozila

Starija vozila generalno nose nize kasko premije (manja vrednost = manji potencijalni gubitak). Grafikon pokazuje inverznu vezu za kasko segment.

![Starost vozila vs cena](../figures/insurer_b/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Pozitivna korelacija izmedju stope kriminaliteta i premije kasko osiguranja. Insurer_B kao trZisno orijentisan igrac primenjuje standardne trzisne faktore lokacije.

![Kriminalitet vs cena](../figures/insurer_b/09_crime_vs_price.png)

### Urbana kategorija

Urbane sredine nose visu cenu zbog gustine saobracaja i veceg kriminaliteta.

![Urbana kategorija](../figures/insurer_b/10_urban_category.png)

### Tip goriva

Razlike po tipu goriva reflektuju vrednost vozila i specificne rizike po kategoriji.

![Tip goriva](../figures/insurer_b/11_fuel_type.png)

---

## 4. Fransiza

Insurer_B ima srednju fransizu od **€108.71** i medijanu od **€150.00** — identicnu medijanu kao Insurer_A, ali nizu srednju vrednost. Ovo govori da i kod Insurer_B vecina klijenata ima fransizu od €150, ali ima vise klijenata sa nizom franSizom od Insurer_A.

Sa franSizom od €150, Insurer_B deli rizik malih steta sa klijentom slicno kao Insurer_A. Ovaj nivo fransize je trzisni standard koji balansira dostupnost premije i pokrivenost bez fransize.

![Fransiza](../figures/insurer_b/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_B je najbliZi "referentnom" osiguravacu na trzistu:
- **Cena**: -1.69% ispod proseka — prakticno neutralno
- **Pokrivenost**: 80.5% — visoka ali ne dominantna
- **CFY osetljivost**: -3.519 EUR/godini — iznad proseka, nagradjuje dobre vozace
- **Std devijacija**: €75.55 — umerena, predvidljiva
- **Maks. cena**: €1,252 — konzervativna gornja granica

![Poredenje sa konkurentima](../figures/insurer_b/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_B je solidan, pouzdan trzisni igrac koji ne eksperimentiSe sa ekstremnim strategijama. Sa 80.5% pokrivenoscu i cenama bliskima trzisnom proseku, pozicioniran je kao sigurna opcija za veRovatno najsiri moguci segment — klijente koji zele "fer cenu" bez iznenadenja. Jaka osetljivost na bezstetetne godine (-3.519) govori da aktivno nagradjuje lojalnost i dobre vozace.

### Zasto biraju te korisnike?

Insurer_B blago favorizuje kase pokrivenost (32.3% vs 30.3%) i vozace sa dobrom istorijom. Nije fokusiran na mlade vozace ni na specificne starosne grupe — cilja sirokogrupu "standardnih" vozaca. Gornja granica od €1,252 znaci da ne preuzima najrizicnije profile.

### Zasto su cene takve?

Neutralna cenovna pozicija je svesna strategija koja privlaci klijente koji nisu ekstremno osetljivi na cenu ali ni ne traze luksuz. Jak CFY sistem (-3.519) je marketinski alat za privlacenje i zadrzavanje dobrih vozaca koji donose profitabilne premije uz nizak rizik steta.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — bazni faktor
2. **Bezstetetne godine** (-3.519 EUR/godini) — jaci od trzisnog proseka
3. **Starost vozaca** — standardni riziko faktor
4. **Vrednost vozila** (+0.735 EUR/1,000 EUR) — umeren efekat
5. **Lokacija** — standardni trzisni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Jak bonus-malus sistem nagradjuje dobre vozace; Predvidljive, stabilne cene (std €75.55 vs €115.55 kod A); Visoka pokrivenost trzista (80.5%); Prihvata kasko segment |
| **Slabosti** | Ne nudi nista distinktivno — lako zamenjiv konkurencijom; Gornja granica cene (€1,252) znaci da gubi neke visokorizicne klijente; Nema posebne nise |

---
*Analiza zasnovana na 435,759 ponuda iz block1_train skupa podataka.*
