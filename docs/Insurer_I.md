# Insurer_I — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 53.5% (289,429 od 541,292 ponuda) |
| Srednja cena | €94.85 |
| Medijana cene | €70.01 |
| Raspon cena | €14.05 – €901.98 |
| Pozicija na trzistu | +5.79% prosecno, -4.90% medijalno (bimodalni karakter) |
| Fransiza (medijana) | €0.00 |
| Strategija | Limited_casco specijalist sa zrelim klijentima — najnizi udeo mladih vozaca na trzistu, dominantni limited_casco fokus, gotovo ignorise vrednost vozila kao faktor, bimodalna cenovna distribucija. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_I ima neobicnu karakteristiku: prosecna devijacija od trzisnog proseka je **+5.79%** (skuplje od proseka) ali medijalna devijacija je **-4.90%** (jeftinije od proseka). Ova **naizgled protivreCna kombinacija** je kljucni signal bimodalne cenovne distribucije.

Sta to znaci? Insurer_I je:
- Jeftiniji od proseka za vecinu tipicnih klijenata (medijana -4.90%)
- Ali skupljiji od proseka za visokorizicne/atipicne klijente (prosek +5.79%)

Razlika izmedju srednje (€94.85) i medijane (€70.01) je ~€24.8 — znacajniji desni rep, gde visokorizicni klijenti nose skuplje premije koje dizu srednju vrednost gore.

Standardna devijacija od €71.10 i maksimalna cena od €901.98 su umerene. Insurer_I ne prihvata ekstremo visokorizicne profile.

![Distribucija cena](../figures/insurer_i/01_price_distribution.png)

### Pozicija na trzistu

Bimodalan karakter pozicioniranja: Insurer_I je "jeftin za dobrog klijenta, skup za loseg". Ovo je sofisticirani pristup cenovnoj diskriminaciji — privlacis profitabilne klijente niskim cenama, a naplacujes visoko za rizicne koje i dalje prihvatas.

Medijalna devijacija od -4.90% znaci da polovina klijenata dobija cenu ispod trzisnog proseka. Prosecna devijacija od +5.79% znaci da drugi kraj distribucije placa znacajno vise.

![Pozicija na trzistu](../figures/insurer_i/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_I | Trzisni prosek |
|---|---|---|
| **Limited casco** | **53.4%** | 44.0% |
| Casco | 29.8% | 30.3% |
| MTPL | **16.8%** | 25.7% |

**Insurer_I je LIMITED CASCO specijalist** — sa 53.4% limited_casco (za 9.4 pp iznad trzisnog proseka) i samo 16.8% MTPL (za 8.9 pp ispod proseka).

Limited_casco je "srednji put" osiguranja: vece pokricenosti od MTPL ali jeftinije od punog kasko. Ovo privlaci klijente koji su racionalni u planiranju — ne kupuju minimum, ali ne traze ni premium.

Najnizi MTPL udeo (16.8%) na trzistu medu prvih sest osiguravaca direktno govori da Insurer_I ne targetira cenovne osetljive klijente koji traze minimum. Kasko udeo (29.8%) je blizak trzisnom proseku.

![Tip pokrivenosti](../figures/insurer_i/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_I | Trzisni prosek |
|---|---|---|
| **18-25** | **21.7%** | ~32% |
| 26-35 | 28.2% | ~27% |
| **36-45** | **20.3%** | ~16% |
| **46-55** | **14.9%** | — |
| **56-65** | **10.0%** | — |
| 65+ | 5.0% | — |

**Insurer_I ima NAJNIZI udeo mladih vozaca (18-25) na trzistu: samo 21.7%** — gotovo upola manje od trzisnog proseka (~32%). Istovremeno, grupe 36-45, 46-55 i 56-65 su znacajno iznad proseka.

Ovo je zrelje demographics na trzistu pored Insurer_J. Insurer_I svesno ili efektivno privlaci starije, iskusnije vozace:
- 21.7% mladih (18-25) vs 32% prosek — dramaticno nisko
- 50.2% starijih od 36 godina vs ~30% prosek — dramaticno visoko

Zreliji klijenti:
- Imaju duzu vozacku istoriju (vise bezstetetnih godina)
- Kupuju limited_casco (racionalni, ne minimum i ne premium)
- Imaju nizi rizik steta
- Manje menjaju osiguravaca

Ovo je izuzetno profitabilan segment.

![Starosni profil kupaca](../figures/insurer_i/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_I primenjuje popust od **-2.898 EUR po godini bez stete** — blisko ali ispod trzisnog proseka (~-3 EUR/godini). Umeren CFY sistem.

Iznenadujuce niska osetljivost za osiguravaca koji cilja zrelije vozace sa dobrom istorijom. Mozda je objasnjenje da Insurer_I vec "selektuje" dobre vozace kroz starosni profil, pa mu nije potreban agresivan CFY sistem da ih privuce.

![Bezstetetne godine vs cena](../figures/insurer_i/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_I naplacuje **+0.228 EUR na svakih 1,000 EUR vrednosti vozila** — **NAJSLABIJI efekat vrednosti vozila na trzistu**, daleko ispod proseka.

Razlika izmedju vozila od €10,000 i €50,000 iznosi samo ~€9 godisnje — gotovo zanemarljiva.

Ovo je fascinantna strateska odluka. Insurer_I prakticki **ignorise vrednost vozila** kao faktor cene. Za limited_casco klijenta, vrednost vozila je relevantna jer se naknada pri totalnoj steti bazira na vrednosti vozila. Ali Insurer_I ne koristi tu dimenziju.

Moguce objasnjenje: Insurer_I ima fiksne premije po riziko profilu vozaca, ne po vrednosti vozila. Ovo je neuobicajeno i moze biti i prednost (privlaci vlasnike skupih vozila koji placaju manje nego kod konkurencije) i slabost (potplaCuje rizik skupih vozila).

![Vrednost vozila vs cena](../figures/insurer_i/05_vehicle_value_vs_price.png)

### Starost vozila

Standardni efekti po starosti vozila.

![Starost vozila vs cena](../figures/insurer_i/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Zreliji klijenti su cesto u suburbanijim podrucjima sa nizim kriminalitetom — ovo moze uticati na geografski profil portfolija.

![Kriminalitet vs cena](../figures/insurer_i/09_crime_vs_price.png)

### Urbana kategorija

Starija demografija su cesto manje urbana, sto moze znatiti nizi prosecni kriminalitetni rizik.

![Urbana kategorija](../figures/insurer_i/10_urban_category.png)

### Tip goriva

Zreliji vozaci mogu imati diversifikovaniji miks vozila po tipu goriva.

![Tip goriva](../figures/insurer_i/11_fuel_type.png)

---

## 4. Fransiza

Insurer_I ima srednju fransizu od **€3.35** i medijanu od **€0.00** — nulta fransiza za vecinu klijenata. Ovo je konzistentno sa zrelim profilom klijenta koji ceni kompletnost pokrivenosti bez sopstvenog ucesca.

Nulta fransiza za limited_casco klijenta koji vec placa visu premiju nego MTPL ima smisla: platite fer premiju, ali imate kompletnu zaStitu bez doplate.

![Fransiza](../figures/insurer_i/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_I se istice specificnim kombinacijama:
- **Bimodalna devijacija**: +5.79% prosecno, -4.90% medijalno
- **Limited casco udeo**: 53.4% — NAJVISIH na trzistu
- **MTPL udeo**: 16.8% — NAJNIZI na trzistu (medu prvih 6)
- **Mladi vozaci**: 21.7% — NAJNIZI na trzistu
- **Vrednost vozila efekat**: +0.228 — NAJNIZI na trzistu (gotovo nula)

![Poredenje sa konkurentima](../figures/insurer_i/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_I je sofisticirani limited_casco specijalist koji targetira zrelu, iskusnu demografiju. Sa 53.5% pokrivenoscu trzista, dominantnim limited_casco fokusom (53.4%), i najnizim udelom mladih vozaca na trzistu (21.7%), Insurer_I je jasno orijentisan ka profitabilnom mid-market segmentu koji kupuje srednju pokrivenost i ima nizak rizik steta. Bimodalna cenovna struktura mu omogucava da bude kompetitivan za dobre rizike a naplacuje vise za slabije.

### Zasto biraju te korisnike?

Insurer_I efektivno odbija ili nije atraktivan za mlade vozace (18-25: samo 21.7%) i MTPL klijente (16.8%). Privlaci zrele vozace koji:
1. Kupuju limited_casco (ne minimum, ne premium)
2. Imaju dugu vozacku istoriju
3. Nisu ekstremno osetljivi na cenu (mala cenovna razlika ne menja ih)
4. Preferiraju nultu fransizu uz fer premiju

### Zasto su cene takve?

Bimodalna cena je rezultat sofisticirane aktuarske analize: niske cene za standardne profile (medijana -4.90%) privlace dobar rizik, dok visoke cene za atipicne profile (+5.79% prosek) naknaDjuju preuzeti rizik. Gotovo ignorisanje vrednosti vozila (+0.228) je neuobicajena ale konzistentna sa teorijom da Insurer_I ceni vozaca, ne vozilo.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — limited_casco dominira
2. **Starost vozaca** — zreliji vozaci sistematski povoljniji
3. **Bezstetetne godine** (-2.898 EUR/godini) — umeren efekat
4. **Lokacija** — standardni faktor
5. **Vrednost vozila** (+0.228 EUR/1,000 EUR) — gotovo zanemarljiv

### Snage i slabosti

| | |
|---|---|
| **Snage** | Najzreliji portfolio (nizak rizik steta); Dominantan limited_casco fokus (53.4%) — profitabilan miks; Bimodalna cena omogucava privlacenje dobrih rizika; Gotovo bez MTPL klijenata (16.8%) — bez cenovnog pritiska sa dna |
| **Slabosti** | Najnizi udeo mladih vozaca (21.7%) ogranicava budući rast; Gotovo ignorisanje vrednosti vozila (+0.228) moze potceniti rizik skupih vozila; Bimodalna cena moze biti nekonzistentna sa trzisnim ocekivanjima |

---
*Analiza zasnovana na 289,429 ponuda iz block1_train skupa podataka.*
