# Insurer_F — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 66.1% (357,844 od 541,292 ponuda) |
| Srednja cena | €97.40 |
| Medijana cene | €79.13 |
| Raspon cena | €14.11 – €781.35 |
| Pozicija na trzistu | -12.34% ispod trzisnog proseka |
| Fransiza (medijana) | €0.00 |
| Strategija | Selektivan osiguravac koji cilja starije i iskusnije vozace, izbegava grupu 26-35 (anomalija!), nudi nultu fransizu za izabrane profile uz konzistentno nize cene od proseka. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_F ima relativno kompaktnu distribuciju: razlika izmedju srednje vrednosti (€97.40) i medijane (€79.13) je ~€18.3 — umeren desni rep. Standardna devijacija od €66.10 je niska, a maksimalna cena od **€781.35 je najniza u gornjoj grupi** (slicno kao Insurer_D sa €858). Konzervativna gornja granica govori o selektivnom pristupu riziku.

Medijana od €79.13 je relativno niska — tre4a najniza na trzistu (posle Insurer_A €67.80 i Insurer_G €70.35). Ovo je konzistentno sa pozicijom -12.34% ispod trzisnog proseka.

Kombinacija: niska medijana + nulta fransiza + konzervativna gornja granica = Insurer_F bira "dobre" rizike i nudi im dobre uslove.

![Distribucija cena](../figures/insurer_f/01_price_distribution.png)

### Pozicija na trzistu

Insurer_F je konzistentno ispod trzisnog proseka sa prosecnom devijacijom od **-12.34%** i medijalnom od **-13.91%**. Medijalna devijacija je veca od prosecne — Insurer_F je jeftiniji za vecinu tipicnih klijenata. Ovo je drugi po velicini "jeftiniji od proseka" signal na trzistu (posle Insurer_A sa -21.48%).

Razlika izmedju prosecnog (-12.34%) i medijalnog (-13.91%) je mala, sto znaci konzistentno snizenje kroz celu distribuciju. Insurer_F nema iznenadujuce skupe segmente — primenjuje uniformno popuste.

![Pozicija na trzistu](../figures/insurer_f/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_F | Trzisni prosek |
|---|---|---|
| Limited casco | 41.3% | 44.0% |
| **Casco** | **35.2%** | 30.3% |
| MTPL | 23.5% | 25.7% |

Insurer_F ima **visok udeo kasko (35.2% — drugi najvisi na trzistu, posle Insurer_J sa 39.5%)** i nizak udeo MTPL (23.5% — ispod proseka). Ovo je jasan signal da Insurer_F cilja klijente koji kupuju kompletnu zastitu.

Kombinacija visokog kasko udela + niskih cena + nulte franSize je atraktivna ponuda za klijenta koji zeli kompletno osiguranje bez sopstvenog ucesca.

![Tip pokrivenosti](../figures/insurer_f/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_F | Trzisni prosek |
|---|---|---|
| 18-25 | 33.3% | ~32% |
| **26-35** | **16.1%** | ~27% |
| 36-45 | 19.1% | ~16% |
| 46-55 | 15.3% | — |
| 56-65 | 10.2% | — |
| 65+ | 6.0% | — |

**Ovo je NAJUPADLJIVIJA anomalija u celom skupu podataka.** Insurer_F ima:
- Grupu 26-35: **samo 16.1%** — gotovo upola manje od trzisnog proseka (~27%)
- Grupu 36-45: **19.1%** — znacajno iznad proseka (~16%)
- Grupu 46-55: **15.3%** — iznad proseka
- Grupu 65+: **6.0%** — iznad proseka

Insurer_F ima normalnu zastupljenost mladih (18-25: 33.3%), ali dramaticno underrepresents vozace 26-35 i prenaglaseno zastuplja vozace 36+. Ovo moze biti:

1. **Svesna selekcija**: Insurer_F ima kriterijume koji diskvalifikuju tipicne 26-35 profila (mozda vozila odredjenog tipa koja ta grupa preferira, ili lokacije gde ta grupa zivi)
2. **Cenovni signal**: Insurer_F moze biti relativno skupi za 26-35 grupu u poredjenju sa jeftinom alternativom (Insurer_A koji je cca -21% ispod proseka posebno privlaci tu grupu)
3. **Produktni miks**: 26-35 mozda preferiraju jeftiniji MTPL/limited_casco, dok Insurer_F ima visok kasko fokus

Ova anomalija je kljucni podatak za razumevanje kako Insurer_F funkcionise — nesto sistematski odbija ili nije atraktivno za 26-35 generaciju.

![Starosni profil kupaca](../figures/insurer_f/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_F primenjuje popust od **-3.139 EUR po godini bez stete** — nesto iznad trzisnog proseka (~-3 EUR/godini), ali umeren. Nagradivanje dobre vozacke istorije je konzistentno sa strategijom privlacenja zrelijih, iskusnijih vozaca.

![Bezstetetne godine vs cena](../figures/insurer_f/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_F naplacuje **+0.554 EUR na svakih 1,000 EUR vrednosti vozila** — relativno slab efekat, slican Insurer_D (+0.559). Razlika izmedju vozila od €10,000 i €50,000 iznosi ~€22 godisnje.

Slab efekat vrednosti vozila, kombinovan sa visokim kasko udelom, sugerise da Insurer_F ne diskriminise agresivno po vrednosti vozila unutar svog selektovanog klijentskog segmenta.

![Vrednost vozila vs cena](../figures/insurer_f/05_vehicle_value_vs_price.png)

### Starost vozila

Inverzna veza za kasko segment — starija vozila nose nize premije.

![Starost vozila vs cena](../figures/insurer_f/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Pozitivna korelacija sa kriminalitetom. Insurer_F sa selekcijom starijih vozaca mozda ima specificnu geografsku distribuciju (suburbana/ruralna podrucja gde ta demografija dominira).

![Kriminalitet vs cena](../figures/insurer_f/09_crime_vs_price.png)

### Urbana kategorija

Stariji vozaci su cesto iz suburbanij ili ruralnih podrucja, sto moze rezultovati u specficnom urbanom profilu klijenata Insurer_F.

![Urbana kategorija](../figures/insurer_f/10_urban_category.png)

### Tip goriva

Starija vozila cesto koriste dizel ili benzin. Distribucija po gorivu reflektuje profil klijenata.

![Tip goriva](../figures/insurer_f/11_fuel_type.png)

---

## 4. Fransiza

Insurer_F ima srednju fransizu od **€4.14** i medijanu od **€0.00** — prakticno nulta fransiza, slicno Insurer_D. Ovo je drugi osiguravac sa nultom medijanom fransize.

Kombinacija niske cene (-12.34% ispod proseka) i nulte fransize je veoma atraktivna za klijente koji zele kompletnu zastitu bez sopstvenog ucesca. Za razliku od Insurer_D (koji je blizu trzisnog proseka po ceni), Insurer_F nudi i nultu fransizu I nize cene.

Kako je to moguce? Insurer_F mora biti strogo selektivan — prihvata samo profile sa niskim rizikom steta (zreliji vozaci, dobra vozacka istorija), pa je ocekivani isplatni trosak po polici dovolno nizak da opstane nulta fransiza uz nize cene.

Ovo je potencijalno najkompetitivnija ponuda na trzistu za pravog profil klijenta: jeftinija od proseka + nulta fransiza.

![Fransiza](../figures/insurer_f/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_F ima jedinstvenu kombinaciju:
- **Cena**: -12.34% ispod proseka — znacajno jeftiniji
- **Fransiza**: €0 medijana — ista kao Insurer_D, bez doplate klijenta
- **Kasko udeo**: 35.2% — visok
- **Maks. cena**: €781 — jedna od najnizih gornjix granica
- **Anomalija 26-35**: 16.1% — upola od trzisnog proseka

![Poredenje sa konkurentima](../figures/insurer_f/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_F je precizno fokusiran "cherry-picker" — prisustvo na 66.1% trzista uz dramaticno underrepresentovanu grupu 26-35 govori da se ili svesno ili efektivno fokusira na zrele vozace (36+). Sa nultom franSizom i cenama -12.34% ispod proseka, nudi izuzetno kompetitivnu ponudu za pravi segment — ali taj segment je uzak i specfican.

### Zasto biraju te korisnike?

Insurer_F efektivno bira vozace 36+ koji imaju dobru vozacku istoriju, kupuju kasko, i preferiraju potpunu pokrivenost bez fransize. Ovi profili imaju nizak rizik steta, sto Insurer_F moze kompenzovati niskim cenama i nultom franSizom. Gubitak grupe 26-35 (koja ima visok rizik steta) je verovatno svesna strateska odluka.

### Zasto su cene takve?

Niske cene su moguce jer Insurer_F bira niskorizicne profila. Sto su klijenti stariji, iskusniji i sa boljom vozackom istorijom, to su ocekivane isplate manje. Nulta fransiza je moguca jer klijenti sa manje steta retko je koriste, a premija pokriva retke ali vece stete. Striktan izborom segmenta kompenzuje se liberalnim uslovima.

### Kljucni faktori cena (rangirani)

1. **Starost vozaca** — kljucni filter (izrazito povoljniji za 36+)
2. **Tip pokrivenosti** — kasko fokus
3. **Bezstetetne godine** (-3.139 EUR/godini) — umeren ali prisutan
4. **Vrednost vozila** (+0.554 EUR/1,000 EUR) — slab efekat
5. **Lokacija** — standardni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Nulta fransiza + cene -12.34% = jedna od najkompeticijalnijih ponuda na trzistu za pravi profil; Nizak rizik portfolija zbog selekcije zrelih vozaca; Visok kasko udeo (35.2%) — profitabilan miks |
| **Slabosti** | Dramaticno niska zastupljenost 26-35 grupe (16.1%) — strukturni problem koji ogranicava rast; Uski ciljni segment — ranjiv na demografske promene; Nulta fransiza izlaze moralnom hazardu od strane selektovanih klijenata |

---
*Analiza zasnovana na 357,844 ponuda iz block1_train skupa podataka.*
