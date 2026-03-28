# Mandarine — Detaljna Dokumentacija Analiza

## Sadrzaj

1. [Pregled Projekta](#1-pregled-projekta)
2. [Dataset](#2-dataset)
3. [Analiza Cena po Osiguravacu](#3-analiza-cena-po-osiguravacu)
4. [Analiza Nedostajucih Vrednosti](#4-analiza-nedostajucih-vrednosti)
5. [Analiza Pokrivenosti Police](#5-analiza-pokrivenosti-police)
6. [Analiza Profila Vozaca](#6-analiza-profila-vozaca)
7. [Analiza Karakteristika Vozila](#7-analiza-karakteristika-vozila)
8. [Analiza Lokacije i Demografije](#8-analiza-lokacije-i-demografije)
9. [Analiza Fransize](#9-analiza-fransize)
10. [Segmentacija Kupaca (K-Means)](#10-segmentacija-kupaca-k-means)
11. [Strateska Analiza Trzista](#11-strateska-analiza-trzista)
12. [Detekcija Autsajdera (Outlier)](#12-detekcija-autsajdera-outlier)
13. [Kljucni Zakljucci](#13-kljucni-zakljucci)

---

## 1. Pregled Projekta

Projekat "mandarine" je analiza konkurentskog trzista osiguranja. Cilj je obrnuto-inzinjeringom rekonstruisati logiku cena 11 osiguravackih kompanija (Insurer_A do Insurer_K) na osnovu ponuda koje su te kompanije dale za iste profile klijenata.

**Notebookovi:**
- `analiza.ipynb` — pocetni notebook za ucitavanje i pregled podataka
- `complete_analysis.ipynb` — kompletna EDA u 81 celiji sa 32 vizualizacije

---

## 2. Dataset

**Fajl:** `data/block1_train.parquet`

| Karakteristika | Vrednost |
|---|---|
| Broj ponuda (redova) | 541,292 |
| Broj kolona | 155 |
| Vremenski period | 4 nedelje |
| Memorija | ~3,446 MB |

### Struktura kolona

| Tip | Broj | Opis |
|---|---|---|
| Cene (`_price`) | 11 | Jedna po osiguravacu (A-K) — ciljna varijabla |
| Fransiza (`_deductible`) | 11 | Iznos fransize po osiguravacu |
| Feature kolone | 132 | Podaci o polici, vozacu, vozilu, lokaciji |
| ID | 1 | `quote_id` |

### Napomena o nedostajucim cenama

Nedostajuce vrednosti u kolonama cena **nisu greske u podacima** — one znace da taj osiguravac nije hteo da ponudi cenu za dati profil klijenta (namerno odbijanje). To je sama po sebi vazna informacija za analizu.

---

## 3. Analiza Cena po Osiguravacu

### 3.1 Pokrivenost ponuda

Svaki osiguravac ne daje ponudu za svaki profil. Analiza racuna koliki procenat od 541,292 ponuda svaki osiguravac pokrije:

| Osiguravac | Pokrivenost | Srednja cena |
|---|---|---|
| Insurer_A | 97.4% | (highest coverage) |
| Insurer_B | ~75% | — |
| Insurer_C | ~80% | — |
| Insurer_H | 21.0% | (lowest coverage) |
| Prosek | 66.1% | — |

**Zakljucak:** Insurer_H je izuzetno selektivan — daje ponudu samo za 1 od 5 profila. Insurer_A je dominantan sa skoro univerzalnom pokrivenoscu.

![Pokrivenost i prosecne cene po osiguravacu](figures/insurer_coverage_and_prices.png)

### 3.2 Distribucija cena

Za svakog od 11 osiguravaca analizirana je distribucija cena:
- Histogram cena (12-panel grid)
- Box plot poredenje svih osiguravaca

Ovo otkriva:
- Raspon cena (min/max)
- Simetricnost distribucije (da li ima leve/desne repove)
- Outliere (ekstremne cene)

![Distribucija cena po osiguravacu](figures/price_distributions.png)

![Box plot poredenje cena](figures/price_boxplot_comparison.png)

### 3.3 Korelaciona matrica cena

Izracunata je Pearsonova korelacija izmedju cena svih parova osiguravaca. Visoka korelacija znaci da dve kompanije koriste slicnu logiku cenovnika.

**Kljucni rezultati:**

| Par | Korelacija | Interpretacija |
|---|---|---|
| Insurer_A & Insurer_C | 0.935 | Skoro identicna strategija |
| Insurer_A & Insurer_D | 0.933 | Skoro identicna strategija |
| Insurer_A & Insurer_B | 0.925 | Vrlo slicna strategija |

**Zakljucak:** Insurer_A, C i D deluju kao klaster koji sledi istu logiku cena. To sugerise da moz ciljaju isti segment i koriste slicne faktore rizika.

![Korelaciona matrica cena osiguravaca](figures/price_correlation_matrix.png)

---

## 4. Analiza Nedostajucih Vrednosti

### 4.1 Uzorak nedostajucih cena

Pitanje: da li osiguravaci slicno biraju koje profile odbijaju?

**Metoda:**
1. Kreirana binarna matrica (1 = cena postoji, 0 = nedostaje) za svih 11 osiguravaca
2. Izracunata korelacija izmedju vzoraca nedostajucih vrednosti
3. Vizualizovano kao heatmap

**Nalaz:** Neki osiguravaci imaju veoma slicne uzorke odbijanja (izbegavaju iste profile), dok drugi odbijaju potpuno razlicite profile.

![Sumarni pregled nedostajucih vrednosti](figures/missing_values_summary.png)

![Heatmap uzoraka nedostajucih cena](figures/missing_pattern_heatmap.png)

![Korelacija izmedju uzoraka odbijanja](figures/missing_correlation.png)

---

## 5. Analiza Pokrivenosti Police

### 5.1 Tip pokrivenosti (Coverage Type)

**Kolona:** `coverage` (kategoricka)

| Tip | Broj ponuda | Procenat |
|---|---|---|
| Limited_casco | 238,176 | 44.0% |
| Casco | 163,742 | 30.3% |
| MTPL (obavezno) | 139,374 | 25.7% |

**Napomena:** Casco je najskuplji tip pokrivenosti, MTPL je najjeftiniji (zakonski minimum).

Analiza prikazuje razliku u cenama po tipu pokrivenosti za svakog osiguravaca.

![Distribucija tipa pokrivenosti](figures/coverage_type_distribution.png)

![Cene po tipu pokrivenosti](figures/price_by_coverage_type.png)

### 5.2 Ucestanost placanja

**Kolona:** `payment_frequency`

| Nacin placanja | Broj | Procenat |
|---|---|---|
| Mesecno | 529,806 | 97.9% |
| Godisnje | 11,486 | 2.1% |

**Zakljucak:** Trziste je gotovo iskljucivo mesecna placanja. Godisnja placanja su zanemarljiva.

![Ucestanost placanja](figures/payment_frequency.png)

### 5.3 Korelacija bezstitetnih godina sa cenom

**Kolona:** `claim_free_years` — broj godina bez stete (moze biti negativan zbog bonus-malus sistema)

Negativne vrednosti su **validne** — predstavljaju vozace koji su imali stete i kojima se racunaju kazneni bodovi.

Analizirana je korelacija ove kolone sa cenama po osiguravacu.

**Ocekivani nalaz:** Vise bezstetetnih godina → niza premija.

![Distribucija bezstetetnih godina](figures/claim_free_years_distribution.png)

![Korelacija bezstetetnih godina sa cenama](figures/claim_free_correlation.png)

---

## 6. Analiza Profila Vozaca

### 6.1 Starost ugovaraoca (Contractor Age)

**Izvor:** Izracunato iz kolone `contractor_birthdate`

| Statistika | Vrednost |
|---|---|
| Srednja starost | 38.1 godina |
| Medijana | 34 godine |
| Standardna devijacija | 15.6 |
| Raspon | 18 – 102 godine |
| Q1 (25. percentil) | 25 godina |
| Q3 (75. percentil) | 48 godina |

Kreiranje **kategorija starosti** za grupnu analizu cena:
- Mladi vozaci (18-25)
- Odrasli (26-35, 36-50)
- Stariji vozaci (51+)

![Distribucija starosti ugovaraoca](figures/contractor_age_distribution.png)

![Cene po kategoriji starosti](figures/price_by_age_category.png)

### 6.2 Vlasnistvo i nacin koristenja vozila

**Kolona:** `is_driver_owner`

| Status | Broj | Procenat |
|---|---|---|
| Vlasnik = vozac | 540,834 | 99.9% |
| Nije vlasnik | 458 | 0.1% |

**Kolona:** `usage`

| Tip | Broj | Procenat |
|---|---|---|
| Privatna upotreba | 541,292 | 100.0% |

**Zakljucak:** Dataset je gotovo potpuno homogen — svi su vlasnici koji privatno koriste vozilo. Nema poslovnih vozila, nema vozaca koji nisu vlasnici.

![Vlasnistvo vozila](figures/driver_ownership.png)

![Tip koristenja vozila](figures/usage_type.png)

### 6.3 Drugi vozac

**Kolona:** `second_driver_birthdate` (prisustvo = postoji drugi vozac)

| Status | Broj | Procenat |
|---|---|---|
| Postoji drugi vozac | 0 | 0.0% |
| Nema drugog vozaca | 541,292 | 100.0% |

**Zakljucak:** U citavom datasetu nema ni jednog profila sa dodatnim vozacem. Ovo je vazna karakteristika dataseta za modeliranje.

![Prisustvo drugog vozaca](figures/second_driver_presence.png)

---

## 7. Analiza Karakteristika Vozila

### 7.1 Marka vozila

**Kolona:** Kategoricka, vrednosti su heshirani identifikatori (anonimizovane marke).

Prikaz top 20 marki po ucestalosti. Ovo omogucava razumevanje koji tipovi vozila dominiraju u datasetu.

### 7.2 Nova vrednost vozila (Vehicle New Value)

**Kolona:** Vrednost vozila u trenutku kupovine (numericki)

Analizirana distribucija:
- Histogram vrednosti
- Kreiranje kategorija: Budget / Mid-Range / Premium / Luxury (kvaratilima)
- Korelacija vrednosti vozila sa cenom osiguranja

**Ocekivani nalaz:** Skuplja vozila → visa premija.

![Distribucija vrednosti vozila](figures/vehicle_value_distribution.png)

### 7.3 Starost vozila (Vehicle Age)

**Kolona:** Izracunato iz datuma registracije.

Distribucija starosti vozila u floti, kao i uticaj starosti na premiju.

![Distribucija starosti vozila](figures/vehicle_age_distribution.png)

### 7.4 Administrativni zastavice (Administrative Flags)

Binarne kolone koje oznacavaju posebne karakteristike police/vozila.

Analiza distribucije i uticaja tih zastavica na cene.

![Administrativni zastavice](figures/administrative_flags.png)

---

## 8. Analiza Lokacije i Demografije

### 8.1 Geografska distribucija

**Kolona:** Postanski brojevi (anonimizovani)

- Prikaz top postanskih brojeva po broju ponuda
- Scatter plot geografske distribucije ponuda (ako postoje lat/lon kolone)

![Top postanski brojevi](figures/top_postal_codes.png)

### 8.2 Stopa kriminala po podrucju

**Kolona:** Kriminaliteta (broj krivicnih dela na 1000 stanovnika)

Analiza:
1. Distribucija stope kriminala (histogram)
2. Korelacija sa cenama osiguravaca (scatter plot + trend linija)

**Hipoteza:** Vise stope kriminala → veci rizik od krade/vandalizma → visa premija.

![Analiza stope kriminala](figures/crime_analysis.png)

---

## 9. Analiza Fransize

### 9.1 Statistike fransize po osiguravacu

**Vazna napomena:** Kolone fransize su dostupne i u **test skupu podataka**, sto ih cini kriticnim prediktorima za modeliranje.

Primer statistika:

| Osiguravac | Broj ponuda | Srednja fransiza | Medijana | Std Dev | Min | Max |
|---|---|---|---|---|---|---|
| Insurer_D | 403,079 | 0.667 | 0.0 | 19.61 | 0.0 | 2,500 |
| Insurer_I | 289,429 | 3.352 | 0.0 | 57.04 | 0.0 | 2,500 |
| Insurer_F | 357,844 | 4.138 | — | — | 0.0 | — |

### 9.2 Odnos cene i fransize

- Scatter plot: cena vs. fransiza po osiguravacu
- Analiza odnosa cena/fransiza (value metrika za klijenta)

![Distribucija fransize po osiguravacu](figures/deductible_distributions.png)

![Cena u odnosu na fransizy](figures/price_vs_deductible.png)

![Odnos cena/fransiza](figures/price_deductible_ratio.png)

---

## 10. Segmentacija Kupaca (K-Means)

### 10.1 Priprema podataka

**Features koriscene za klasterizaciju:**
- Starost ugovaraoca
- Bezstetetne godine
- Vrednost vozila
- Starost vozila
- Stopa kriminala u oblasti
- Ostale kljucne karakteristike

**Preprocessing:**
1. Izbor relevantnih kolona
2. Uklanjanje redova sa `NaN` vrednostima
3. `StandardScaler` normalizacija (srednja vrednost = 0, std = 1)

### 10.2 Odredjivanje optimalnog broja klastera

**Metoda:** Elbow curve — za k od 2 do 10 racuna se inercija (within-cluster sum of squares).

Cilj je pronaci tacku pregiba gde dodavanje novih klastera vise ne donosi znacajno smanjenje inercije.

![Elbow curve za odredjivanje optimalnog k](figures/elbow_curve.png)

### 10.3 K-Means klasterizacija (k=5)

**Algoritam:** K-Means, `random_state=42`, `n_init=10`

**Rezultat:** 5 razlicitih segmenata kupaca.

**Segment profili** (srednje vrednosti po segmentu za svaku features):
- Svaki segment ima unikatan profil vozaca/vozila
- Segmenti se razlikuju po starosti, bogatstvu (vrednost vozila), rizicnosti (bezstetetne godine) i lokaciji

### 10.4 PCA Vizualizacija

**Metoda:** Principal Component Analysis smanjuje dimenzionalnost na 2D za vizualizaciju.

Tacke su obojene po segmentu — vizualno pokazuje koliko su segmenti odvojeni u prostoru featura.

![PCA vizualizacija segmenata kupaca](figures/customer_segments_pca.png)

---

## 11. Strateska Analiza Trzista

### 11.1 Analiza devijacije cena od trzisnog proseka

**Metodologija:**
1. Za svaki profil klijenta racuna se **prosecna trzisna cena** (prosek svih osiguravaca koji su dali ponudu)
2. Za svakog osiguravaca racuna se **procentualno odstupanje** od tog proseka
3. Klasifikacija strategije: precenjenost (overpricing) ili podcenjenost (underpricing)

**Primer rezultata:**

| Osiguravac | Prosecno odstupanje | Medijan odstupanje | Strategija |
|---|---|---|---|
| Insurer_H | +32.51% | +15.60% | Precenjenost |
| Insurer_K | +22.55% | +13.92% | Precenjenost |
| Insurer_E | +16.35% | — | Precenjenost |

![Devijacija cena od trzisnog proseka](figures/pricing_deviation.png)

### 11.2 Analiza trzisnih praznina (Market Gap Analysis)

**Cilj:** Pronaci segmente klijenata sa **visokim obimom** ali **niskom konkurencijom**.

**Metodologija:**
1. Za svaki segment racuna se prosecni broj osiguravaca koji daju ponudu
2. Kombinuje se sa velicinom segmenta i prosecnom cenom
3. Racuna se **opportunity score** = velicina_segmenta / prosecna_konkurencija

**Primer rezultata:**

| Segment | Prosek ponuda | Velicina | Prosecna cena | Opportunity Score |
|---|---|---|---|---|
| Seg_4 | 7.32 | 193,933 | €106.91 | 26,499.82 |

**Interpretacija:** Segmenti sa visokim opportunity score su veliki ali ih manje osiguravaca pokrije — idealna meta za ulazak na trziste.

![Analiza trzisnih praznina](figures/market_gap_analysis.png)

![Heatmap ciljanja segmenata po osiguravacu](figures/insurer_targeting_heatmap.png)

![Cene po segmentima i osiguravacima](figures/price_by_segment_heatmap.png)

---

## 12. Detekcija Autsajdera (Outlier)

### Metoda: IQR (Interkvartilni raspon)

**Kolone analizirane:** `contractor_age`, `claim_free_years`, `vehicle_age`, vrednost vozila

**Formula:**
```
Q1 = 25. percentil
Q3 = 75. percentil
IQR = Q3 - Q1
Donja granica = Q1 - 1.5 * IQR
Gornja granica = Q3 + 1.5 * IQR
```

Svaka vrednost izvan tih granica se smatra autosajderom.

**Izlaz:** Tabela sa brojem i procentom autsajdera po svakoj features, kao i granicama.

---

## 13. Kljucni Zakljucci

### Dataset karakteristike
- **541,292 ponuda** za period od 4 nedelje
- **11 konkurentskih osiguravaca** sa razlicitim strategijama
- Dataset je **homogen**: 100% privatna upotreba, 99.9% vlasnik = vozac, 0% drugi vozaci
- Nedostajuce cene su **namerne** (odbijanje profila), ne greske

### Konkurentska slika
- Insurer_A dominirani trzeistem (97.4% pokrivenost)
- Insurer_H izuzetno selektivan (21% pokrivenost, skuplje cene)
- Insurer_A, C i D formiraju klaster slicnih cena (korelacija > 0.92)
- Postoji jasna segregacija na "mas-market" i "niche" osiguravace

### Kljucni faktori cena
1. **Tip pokrivenosti** — Casco > Limited_casco > MTPL
2. **Bezstetetne godine** — negativna korelacija sa cenom (bonus-malus)
3. **Vrednost vozila** — pozitivna korelacija
4. **Starost vozaca** — mladi i stari vozaci placaju vise
5. **Lokacija** (stopa kriminala, urbana kategorija)
6. **Fransiza** — dostupna u test skupu (kriticna prednost za modeliranje)

### Trzisne prilike
- 5 razlicitih segmenata kupaca identifikovano K-Means analizom
- Postoje segmenti sa **visokim obimom ali niskom konkurencijom** (market gaps)
- Odredjeni profili su sistematski izbegavani od konkurencije — potencijal za diferencijaciju

### Preporuke za modeliranje
- **Odvojeni modeli po osiguravacu** (11 modela) — svaki uci jedinstvenu logiku
- Gradient Boosting (XGBoost / LightGBM / CatBoost) kao primarni algoritam
- **Fransiza kao kljucni feature** (dostupna u test skupu!)
- Vremenski split za validaciju: nedelje 1-3 train, nedelja 4 validacija
- Pracenje MAE zasebno po svakom osiguravacu

---

*Analiza pokriva 81 celiju koda i 32 vizualizacije sacuvane u direktorijumu `figures/`.*
