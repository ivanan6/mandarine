# Insurer_D — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 74.5% (403,079 od 541,292 ponuda) |
| Srednja cena | €98.46 |
| Medijana cene | €75.83 |
| Raspon cena | €14.01 – €858.63 |
| Pozicija na trzistu | -2.35% ispod trzisnog proseka |
| Fransiza (medijana) | **€0.00 — NULTA FRANSIZA** |
| Strategija | Jedini osiguravac sa prakticno nultom franSizom — cilja klijente koji zele potpunu zastitu bez sopstvenog ucesca, uz trzisne cene i ravnomeran starosni miks. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_D ima razliku izmedju srednje vrednosti (€98.46) i medijane (€75.83) od ~€22.6 — umeren desni rep. Standardna devijacija od €71.32 je konzervativna i govori o predvidljivoj distribuciji.

Maksimalna cena od **€858.63 je NAJNIZA maksimalna cena na trzistu** medu prvih sest osiguravaca (Insurer_G ima €646 ali manju pokrivenost). Ovo je kljucni podatak: Insurer_D konsekventno odbija ili ne nudi cene za najekstremnije rizike. Gornja granica od ~€860 je svesna politika selekcije — osiguravaci koji ne nude cene za najrizicnije profile ne pojavljuju se u repu distribucije.

Kombinacija trzisne cene i nulte fransize govori da Insurer_D prilagodava premiju da pokrije punu rizik bez prebacivanja dela na klijenta.

![Distribucija cena](../figures/insurer_d/01_price_distribution.png)

### Pozicija na trzistu

Insurer_D je blago ispod trzisnog proseka sa prosecnom devijacijom od **-2.35%** i medijalnom od **-4.18%**. Medijalna devijacija je vec niza od prosecne, sto znaci da je Insurer_D jeftiniji za vecinu tipicnih klijenata, ali za rizicne profile moze biti blizu ili iznad proseka.

Cenovna pozicija je konzistentna sa "nulta fransiza = visi interni rizik = blago vise cene nego sto bi bile sa franSizom". Uporedjujuci sa Insurer_A (fransiza €150, medijana -22.72% ispod proseka) i Insurer_D (fransiza €0, medijana -4.18%), razlika od ~18% odgovarajuci je priblizno ekvivalentna vrednosti odbijanja malih steta franSizom.

![Pozicija na trzistu](../figures/insurer_d/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_D | Trzisni prosek |
|---|---|---|
| Limited casco | 39.3% | 44.0% |
| Casco | 33.4% | 30.3% |
| MTPL | 27.3% | 25.7% |

Insurer_D ima najnizi udeo limited_casco od prvih pet osiguravaca (39.3% vs 44% prosek). Istovremeno, i kasko (33.4%) i MTPL (27.3%) su iznad proseka. Ovo sugerise da Insurer_D privlaci klijente koji su skloni da biraju izmedju pune (kasko) i minimalne (MTPL) pokrivenosti, a manje middle-market limited_casco.

Nulta fransiza moze biti posebno atraktivna za kasko klijente: placaju malo visu premiju ali ne moraju brinuti o sopstvenom ucesCu u slucaju stete.

![Tip pokrivenosti](../figures/insurer_d/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_D | Trzisni prosek |
|---|---|---|
| 18-25 | 30.3% | ~32% |
| 26-35 | **30.4%** | ~27% |
| 36-45 | 15.1% | ~16% |
| 46-55 | 11.1% | — |
| 56-65 | 8.0% | — |
| 65+ | 5.2% | — |

Insurer_D ima jedinstven starosni profil: gotovo identicno ucesce grupa 18-25 (30.3%) i 26-35 (30.4%), sto je neuobicajeno. Trzistu dominiraju mladi vozaci (18-25 je uglavnom najbrojnija), ali Insurer_D ima ravnomerniju dvovrsnu raspodelu. Ovo moze biti posledica toga da nulta fransiza posebno privlaci mladu 26-35 grupu — vozaci koji vec imaju nesto iskustva ali cene pokrivenost bez sopstvenog ucesca.

Ucesce 18-25 (30.3%) je ispod trzisnog proseka (32%), ali nije nisko kao kod Insurer_C (27.5%). Insurer_D dakle nije ni izrazito mladomski ni izrazito zreli — balansiran profil.

![Starosni profil kupaca](../figures/insurer_d/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_D primenjuje popust od **-3.452 EUR po godini bez stete** — iznad trzisnog proseka (~-3 EUR/godini), jedan od jacih sistema. Ovo je konzistentno sa nultom franSizom: da bi se dozvolilo klijentu da ne placa franSizu, Insurer_D mora biti selektivan u riziku. Nagradivanje klijenata sa dobrom istorijom voznje je kljucni filter za selekciju profitabilnih klijenata.

Kombinacija nulte fransiza + jakog CFY sistema znaci: Insurer_D cilja vozace koji i nemaju steta i ne bi ni koristili franSizu cesto — ali im je psihol.oski vazno da je ne plate ako je do stete ipak dodje.

![Bezstetetne godine vs cena](../figures/insurer_d/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_D naplacuje **+0.559 EUR na svakih 1,000 EUR vrednosti vozila** — relativno slab efekat vrednosti vozila, jedan od nizih na trzistu. Razlika izmedju vozila od €10,000 i €50,000 prevodi se u svega ~€22 godisnje.

Ovo je interesantno: nulta fransiza bi trebalo da znaci veci rizik za skuplja vozila (jer Insurer_D nosi pun trosak malih steta), ali slab efekat vrednosti vozila sugerise da Insurer_D mozda kompenzuje na drugi nacin — mozda stroznijim kriterijumima prihvatanja skupih vozila ili visokim pokrivenjem kasko klijenata.

![Vrednost vozila vs cena](../figures/insurer_d/05_vehicle_value_vs_price.png)

### Starost vozila

Starija vozila sa nizom vrednoscu nose nize kasko premije.

![Starost vozila vs cena](../figures/insurer_d/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Standardna pozitivna korelacija — kriminalitet povecava rizik i premiju.

![Kriminalitet vs cena](../figures/insurer_d/09_crime_vs_price.png)

### Urbana kategorija

Veca urbanizacija = visi rizik = visa premija.

![Urbana kategorija](../figures/insurer_d/10_urban_category.png)

### Tip goriva

Standardni trzisni efekti po tipu goriva.

![Tip goriva](../figures/insurer_d/11_fuel_type.png)

---

## 4. Fransiza

**Insurer_D je JEDINI osiguravac na trzistu sa prakticno nultom franSizom** (srednja vrednost €0.67, medijana €0.00). Ovo je kljucni diferenciator i najveci strateski argument Insurer_D.

Sta znaci nulta fransiza za klijenta?
- U slucaju bilo kakve stete, klijent ne placa nista sam
- Svaka ogrebotina, manja nezgoda, krada delova — sve pokriva osiguravac bez doplate
- Psihol.oski: klijent moze koristiti osiguranje bez straha od "da li se isplati prijaviti"

Sta to znaci za Insurer_D?
- Prihvata sve sitne stete koje drugi osiguravaci (sa franSizom €150) ne bi obradjivali
- Mora imati vise premije da pokrije povecane ocekivane isplate
- Mora biti izuzetno selektivan u prihvatanju klijenata koji bi zloupotrebljavali nultu franSizu

Posledica: Insurer_D mora biti strictniji u selekciji rizika — otuda gornja granica od €858 (najniza na trzistu), jaci CFY sistem i manji udeo mladih vozaca.

![Fransiza](../figures/insurer_d/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_D se razlikuje od konkurencije jednom kljucnom dimenzijom — nultom franSizom:
- **Cena**: -2.35% ispod proseka — blago jeftiniji
- **Fransiza**: €0 medijana — UNIKATNO na trzistu
- **Maks. cena**: €858.63 — najniza maksimalna cena (selektivan)
- **CFY**: -3.452 EUR/godini — jaci od proseka
- **Std devijacija**: €71.32 — umerenatno predvidljiv

Klijent koji bira izmedju Insurer_A (fransiza €150, cena -21.5%) i Insurer_D (fransiza €0, cena -2.35%) u sustini placa ~19% vise za nultu franSizu. Da li se to isplati zavisi od koliko cesto klijent prijavljuje stete.

![Poredenje sa konkurentima](../figures/insurer_d/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_D je jedinstven igrac koji se diferencira nultom franSizom — nista slicnog ne postoji medu 11 analiziranih osiguravaca. Sa 74.5% pokrivenoscu i cenama bliskima proseku, cilja klijente koji vrednosno procenjuju potpunu zastitu bez sopstvenog ucesca, a ne minimizuju mesecnu premiju. Konzervativna gornja granica (€858) i jak CFY sistem govore o disciplinovanoj selekciji rizika.

### Zasto biraju te korisnike?

Nulta fransiza privlaci klijente koji su oprezni vozaci i zele mir uma bez razmisljanja o tome "da li je steta dovoljno velika da se prijavi". Ravnomeran starosni miks (30.3% vs 30.4% za 18-25 i 26-35) sugerise da nulta fransiza privlaci i mladu odraslu grupu (26-35) koja je vec dovoljno odgovorna da ne zloupo trebljava pokrivenost.

### Zasto su cene takve?

Cene su blisko trzisnom proseku jer Insurer_D mora ugraditi u premiju pun rizik sitnih steta koje drugi prebacuju na klijenta franSizom. Nulta fransiza = visi ocekivani isplatni trosak = vise bazne cene nego sto bi bile sa standardnom franSizom.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — bazni faktor
2. **Bezstetetne godine** (-3.452 EUR/godini) — jak selekcioni filter
3. **Starost vozaca** — standardni faktor rizika
4. **Vrednost vozila** (+0.559 EUR/1,000 EUR) — relativno slab efekat
5. **Lokacija** — standardni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Jedina nulta fransiza na trzistu — snazna diferencijacija; Predvidljive cene (std €71.32); Konzistentan sub-trzisni nivo; Jak CFY sistem nagradjuje dobre vozace |
| **Slabosti** | Nulta fransiza povecava moralny hazard (klijenti prijavljuju i sitne stete); Najniza gornja granica (€858) — propusta profitabilne visoke-vrednost profile; Mora biti strozniji u selekciji da kompenzuje nultu fransizu |

---
*Analiza zasnovana na 403,079 ponuda iz block1_train skupa podataka.*
