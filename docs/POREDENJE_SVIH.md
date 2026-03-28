# Poredenje svih 11 osiguravaca

## Sadrzaj
1. [Pregled svih osiguravaca](#1-pregled-svih-osiguravaca)
2. [Cenovne pozicije](#2-cenovne-pozicije)
3. [Ko koga targetira — starosni profili](#3-ko-koga-targetira--starosni-profili)
4. [Miks pokrivenosti](#4-miks-pokrivenosti)
5. [Fransiza strategije](#5-fransiza-strategije)
6. [Faktorska analiza — sta utice na cenu](#6-faktorska-analiza--sta-utice-na-cenu)
7. [Preklapanje klijenata](#7-preklapanje-klijenata)
8. [Segmentacija trzisnih strategija](#8-segmentacija-trzisnih-strategija)
9. [Kljucni zakljucci](#9-kljucni-zakljucci)

---

## 1. Pregled svih osiguravaca

| Osiguravac | Pokrivenost | Srednja cena | Medijana | Std | Min | Max | Devijacija |
|---|---|---|---|---|---|---|---|
| Insurer_A | **97.4%** | €96.89 | €67.80 | €115.55 | €12.33 | **€4,370** | **-21.48%** |
| Insurer_B | 80.5% | €99.78 | €76.34 | €75.55 | €15.75 | €1,252 | -1.69% |
| Insurer_C | 79.6% | €89.32 | €70.84 | **€62.88** | €12.16 | €1,095 | -6.88% |
| Insurer_D | 74.5% | €98.46 | €75.83 | €71.32 | €14.01 | **€859** | -2.35% |
| Insurer_E | 74.4% | €115.72 | €90.29 | €88.18 | €15.55 | €2,284 | +16.34% |
| Insurer_F | 66.1% | €97.40 | €79.13 | €66.10 | €14.11 | €781 | -12.34% |
| Insurer_G | 58.1% | €84.51 | €70.35 | **€51.65** | €12.48 | **€646** | -11.42% |
| Insurer_H | **21.0%** | €116.09 | €92.44 | €75.96 | €15.20 | €996 | **+39.48%** |
| Insurer_I | 53.5% | €94.85 | €70.01 | €71.10 | €14.05 | €902 | +5.79% |
| Insurer_J | 56.5% | €104.65 | €82.20 | €74.23 | €16.03 | €1,452 | +11.05% |
| Insurer_K | 66.1% | **€124.02** | **€97.14** | €83.57 | €15.71 | €1,336 | +22.00% |

---

## 2. Cenovne pozicije

### Ranking od najjeftinijeg do najskupljeg (po devijaciji od trzisnog proseka)

| Rang | Osiguravac | Devijacija | Karakter |
|---|---|---|---|
| 1 (najjeftiniji) | Insurer_A | -21.48% | Volume dumping |
| 2 | Insurer_F | -12.34% | Selektivno jeftin |
| 3 | Insurer_G | -11.42% | Budget/MTPL specialist |
| 4 | Insurer_C | -6.88% | Konzistentan sub-trzisni |
| 5 | Insurer_D | -2.35% | Near-trzisni (nulta fransiza) |
| 6 | Insurer_B | -1.69% | Referentni trzisni igrac |
| 7 | Insurer_I | +5.79% | Bimodalan — medijalno jeftin |
| 8 | Insurer_J | +11.05% | Premium kasko |
| 9 | Insurer_E | +16.34% | Skupo bez jasnog razloga |
| 10 | Insurer_K | +22.00% | Skupo uz MTPL paradoks |
| 11 (najskuplji) | Insurer_H | +39.48% | Ekstrema nisa za mlade |

![Pokrivenost vs prosecna cena](../figures/comparison/coverage_vs_price_scatter.png)

![Prosecna i medijana cena](../figures/comparison/mean_median_price.png)

![Devijacija od trzisnog proseka](../figures/comparison/deviation_boxplot.png)

---

## 3. Ko koga targetira — starosni profili

| Osiguravac | 18-25 | 26-35 | 36-45 | 46-55 | 56-65 | 65+ | Karakter |
|---|---|---|---|---|---|---|---|
| Insurer_A | **35.5%** | 24.8% | 15.5% | 11.5% | 7.8% | 4.9% | Najmladi portfolio |
| Insurer_B | 30.5% | 27.4% | 16.2% | 12.2% | 8.5% | 5.3% | Trzisni prosek |
| Insurer_C | 27.5% | 28.1% | 17.4% | 12.9% | 8.6% | 5.5% | Blago zreliji |
| Insurer_D | 30.3% | **30.4%** | 15.1% | 11.1% | 8.0% | 5.2% | Ravnomeran 18-35 |
| Insurer_E | 33.1% | 27.9% | 15.3% | 11.2% | 7.6% | 4.8% | Blizu proseka |
| Insurer_F | 33.3% | **16.1%** | 19.1% | 15.3% | 10.2% | 6.0% | GAP u 26-35! |
| Insurer_G | 34.2% | **32.3%** | 13.5% | 9.8% | 6.4% | 3.8% | Najmladi (26-35 dominira) |
| Insurer_H | 38.4% | **49.2%** | 7.8% | 2.4% | 1.5% | 0.7% | **87.6% ispod 35** |
| Insurer_I | **21.7%** | 28.2% | **20.3%** | **14.9%** | 10.0% | 5.0% | Najzreliji (malo mladih) |
| Insurer_J | 22.1% | 23.8% | **20.7%** | **15.8%** | **10.6%** | **6.9%** | Najzreliji ukupno |
| Insurer_K | 33.4% | 25.4% | 16.3% | 11.9% | 8.1% | 5.0% | Blizu proseka |

**Kljucni zakljecak:** TrZiste se deli na dva pola:
- **Mladi vozaci** (Insurer_H, G, A, E): targetiraju 18-35
- **Zreli vozaci** (Insurer_I, J, C, F): targetiraju 36+

![Starosni profili svih osiguravaca](../figures/comparison/age_profile_all.png)

---

## 4. Miks pokrivenosti

| Osiguravac | MTPL | Limited casco | Casco | Dominantna strategija |
|---|---|---|---|---|
| Insurer_A | 26.4% | 43.9% | 29.7% | Trzisni prosek |
| Insurer_B | 24.8% | 42.8% | 32.3% | Blago ka kasku |
| Insurer_C | **22.8%** | 44.7% | 32.5% | Kasko/limited fokus, malo MTPL |
| Insurer_D | 27.3% | 39.3% | 33.4% | Najnize limited_casco |
| Insurer_E | 30.8% | 43.6% | 25.6% | Visok MTPL, malo kasko |
| Insurer_F | 23.5% | 41.3% | **35.2%** | Kasko fokus |
| Insurer_G | **40.6%** | 29.2% | 30.1% | **MTPL dominant** |
| Insurer_H | **54.4%** | 39.2% | **6.4%** | **Gotovo iskljucivo MTPL** |
| Insurer_I | 16.8% | **53.4%** | 29.8% | **Limited casco specialist** |
| Insurer_J | **15.5%** | 45.1% | **39.5%** | **Kasko specialist** |
| Insurer_K | 35.1% | 36.6% | 28.3% | Visok MTPL, skupo |

**Cetiri jasne strategije pokrivenosti:**

1. **MTPL specijalist**: Insurer_H (54.4%), Insurer_G (40.6%), Insurer_K (35.1%)
2. **Kasko specijalist**: Insurer_J (39.5%), Insurer_F (35.2%)
3. **Limited_casco specijalist**: Insurer_I (53.4%)
4. **Trzisni prosek**: Insurer_A, B, C, D, E

![Cene po tipu pokrivenosti](../figures/comparison/price_by_coverage_all.png)

---

## 5. Fransiza strategije

| Osiguravac | Srednja fransiza | Medijana | Karakter |
|---|---|---|---|
| Insurer_D | **€0.67** | **€0.00** | Nulta fransiza — UNIKATNO |
| Insurer_F | €4.14 | **€0.00** | Nulta fransiza |
| Insurer_H | €6.39 | **€0.00** | Nulta fransiza |
| Insurer_I | €3.35 | **€0.00** | Nulta fransiza |
| Insurer_K | €10.92 | **€0.00** | Pretezno nulta |
| Insurer_G | €120.61 | **€0.00** | Bimodalan (ili nulta ili visoka) |
| Insurer_C | €104.22 | **€135.00** | Standardno niska |
| Insurer_A | €116.28 | €150.00 | Standardna €150 |
| Insurer_B | €108.71 | €150.00 | Standardna €150 |
| Insurer_E | €85.70 | €150.00 | Standardna €150 |
| Insurer_J | €119.62 | €150.00 | Standardna €150 |

**Dve grupe:**
- **Nulta fransiza** (D, F, H, I, K, G): klijent ne placa nista u slucaju stete
- **Standardna fransiza €150** (A, B, E, J): klijent snosi prvih €150 stete

Interesantno: osiguravaci sa nultom franSizom nisu nuzno jeftiniji. Insurer_H (+39.48%) i Insurer_K (+22%) su najskuplji ali imaju nultu fransizu. Nulta fransiza je marketinski argument, ne cenovna prednost.

![Poredjenje fransize](../figures/comparison/deductible_comparison.png)

---

## 6. Faktorska analiza — sta utice na cenu

### Bezstetetne godine (CFY) — popust po godini bez stete

| Osiguravac | EUR/godini | Karakter |
|---|---|---|
| Insurer_H | **-6.158** | Daleko najjaci — retencioni mehanizam |
| Insurer_K | -4.432 | Drugi najjaci |
| Insurer_E | -3.645 | Iznad proseka |
| Insurer_B | -3.519 | Iznad proseka |
| Insurer_D | -3.452 | Iznad proseka |
| Insurer_J | -3.305 | Blizu proseka |
| Insurer_F | -3.139 | Blizu proseka |
| Insurer_I | -2.898 | Ispod proseka |
| Insurer_C | -2.604 | Ispod proseka |
| Insurer_G | -2.554 | Ispod proseka |
| Insurer_A | **-2.372** | Najslabiji |

**Zakljucak**: Skupi osiguravaci (H, K) imaju najjace CFY sisteme — to je retencioni mehanizam. Jeftini osiguravaci (A, G) imaju slabije CFY sisteme jer privlace cenom, ne lojalnostnim programima.

### Vrednost vozila — efekat na cenu

| Osiguravac | EUR/1,000 EUR | Karakter |
|---|---|---|
| Insurer_J | **+1.481** | Daleko najjaci — premium kasko |
| Insurer_H | +1.012 | Visok — skuplja vozila skuplji |
| Insurer_C | +0.972 | Visok |
| Insurer_A | +0.926 | Visok |
| Insurer_G | +0.702 | Srednji |
| Insurer_E | +0.696 | Srednji |
| Insurer_B | +0.735 | Srednji |
| Insurer_D | +0.559 | Nizak |
| Insurer_F | +0.554 | Nizak |
| Insurer_K | +0.404 | Nizak |
| Insurer_I | **+0.228** | Gotovo nula — ignorise vrednost vozila |

**Zakljucak**: Insurer_J naplacuje skuplja vozila najagresivnije (+1.481), konzistentno sa kasko fokusom. Insurer_I gotovo ignoriSe vrednost vozila (+0.228), konzistentno sa limited_casco fokusom i zrelim profilom.

---

## 7. Preklapanje klijenata

Kljucno pitanje: klijenti kojih osiguravaca se najvise preklapaju (tj. dobijaju ponude od oba)?

![Heatmap preklapanja klijenata](../figures/comparison/customer_overlap_heatmap.png)

**Interpretacija**: Insurer_A (97.4% pokrivenost) se preklapa gotovo sa svima. Insurer_H (21% pokrivenost) se preklapa malo jer targetira usku nISu. Insurer_I i Insurer_J imaju manje preklapanje sa Insurer_H (drugacija demografija).

---

## 8. Segmentacija trzisnih strategija

Na osnovu svih analiza, 11 osiguravaca se jasno grupise u 5 strategija:

### Strategija 1: Volume/Penetracija
**Insurer_A**
- Cilj: maksimalan trzisni udeo
- Metoda: najnize cene (-21.5%), prihvata sve rizike
- Klijent: svi, posebno mladi (35.5% ispod 25)
- Mehanizam: niske premije + visoke fransize + visoke cene za outliere

### Strategija 2: Trzisni Benchmark
**Insurer_B, Insurer_D**
- Cilj: stabilna pokrivenost uz trzisne cene
- Metoda: cene bliske proseku, unikatni diferencijator (D: nulta fransiza)
- Klijent: sirokogrupi, balansiran profil
- Mehanizam: fer cenovanje + jak CFY sistem

### Strategija 3: Sub-trzisni Selektivan
**Insurer_C, Insurer_F, Insurer_G**
- Cilj: profitabilni mid-market segmenti uz nize cene
- Metoda: selekcija dobrih rizika, sistematski ispod trzisnog proseka
- Klijent: C (zreliji kasko), F (36+ kasko, anomalija 26-35), G (mladi MTPL budget)
- Mehanizam: stroga selekcija → nizi ocekivani troskovi → nize cene

### Strategija 4: Premium Specialist
**Insurer_I, Insurer_J**
- Cilj: profitabilni zreli/bogati segment
- Metoda: J(skuplja vozila/kasko), I (limited_casco/zreli profil)
- Klijent: J (36+, skuplja vozila), I (36+, limited_casco)
- Mehanizam: selekcija profitabilnih demografija + pravedna cenovna diferencijacija

### Strategija 5: Paradoksalna Precenjenost
**Insurer_E, Insurer_H, Insurer_K**
- Cilj: nejasno — skupo bez jasne vrednosne prednosti
- Metoda: sistematski iznad trzisnog proseka (+16% do +39%)
- Klijent: E (neutralan), H (mladi/MTPL), K (neutralan)
- Mehanizam: inercija klijenata, distribucioni monopoli, retencija kroz CFY

---

## 9. Kljucni zakljucci

### Tabelarni pregled distinktivnih osobina

| Osiguravac | Najjaca karakteristika | Najveca slabost |
|---|---|---|
| A | Najjeftiniji (-21.5%), najsira pokrivenost (97.4%) | Visoke fransize, slab CFY sistem |
| B | Najuravnotezeniji, jak CFY (-3.52) | Nema distinktivne nise |
| C | Najkompaktnija distribucija (std €62.88), jak vrednosni faktor | Slab CFY, malo mladih |
| D | JEDINA nulta fransiza uz trzisne cene | Najniza gornja granica (€859) |
| E | Jak CFY (-3.65) | Skupo (+16.34%) bez razloga, paradoks |
| F | Jeftin + nulta fransiza za 36+ profil | Anomalija 26-35 (16.1%), uzan segment |
| G | Najniza medijana (€70.35), najkompaktniji (std €51.65), MTPL focus | Najniza gornja granica (€646), konc. rizik |
| H | Jedinstven mladi MTPL segment, jak CFY (-6.16) | Najskuplji (+39.48%), strukturno ranjiV |
| I | Zreli limited_casco specialist, bimodalna cena | Gotovo ignorise vrednost vozila |
| J | Premium kasko, najjaci vrednosni faktor (+1.48) | Skupo (+11.05%) |
| K | Drugi najjaci CFY (-4.43), prisutan (66.1%) | Najskuplji apsolutno (€124.02), MTPL paradoks |

### Preporuke za modeliranje (ML)

Svaki osiguravac ima **unikatnu cenovnu logiku** koja se ne moze generalizovati:
- Insurer_J zavisi pre svega od vrednosti vozila (+1.481)
- Insurer_H zavisi pre svega od bezstetetnih godina (-6.158)
- Insurer_I gotovo ignoriSe vrednost vozila (+0.228)
- Insurer_G ima najuzi raspon cena (std €51.65) — laksi za predvidanje
- Insurer_A ima najsiri raspon (std €115.55) — tezi za predvidanje

**Preporuka**: Trenirati 11 zasebnih modela, svaki sa odgovarajucim feature importance kalibrisan na specificnosti osiguravaca.

![Korelacijska matrica cena](../figures/comparison/price_correlation_heatmap.png)

![Box plot svih cena](../figures/comparison/price_boxplot_all.png)

---

*Kompleksna analiza 11 osiguravaca na uzorku od 541,292 ponuda iz 4-nedeljnog perioda.*
