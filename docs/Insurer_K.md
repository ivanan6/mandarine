# Insurer_K — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 66.1% (357,687 od 541,292 ponuda) |
| Srednja cena | **€124.02** |
| Medijana cene | **€97.14** |
| Raspon cena | €15.71 – €1,335.96 |
| Pozicija na trzistu | **+22.00% iznad trzisnog proseka** |
| Fransiza (medijana) | €0.00 |
| Strategija | Najskuplji osiguravac u apsolutnom iznosu — +22% iznad proseka uz neobicno visok MTPL udeo, jaki bonus-malus sistem, nulta fransiza, i neutralan starosni profil. Paradoks skupog MTPL osiguranja. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_K ima **NAJVISU srednju cenu na trzistu: €124.02** i **drugu najvisu medijalnu cenu: €97.14** (posle Insurer_H €92.44 — ali Insurer_K je visi u apsolutnom iznosu jer ima vise klijenata). Standardna devijacija od €83.57 je visoka, a maksimalna cena od €1,335.96 je znacajna.

Razlika izmedju srednje (€124.02) i medijane (€97.14) je ~€26.9 — znacajan desni rep. Insurer_K ima visoke premije i za tipicne klijente i za visokorizicne.

Medijana od €97.14 je specificno zanimljiva: cak "prosecni" klijent Insurer_K placa €97, dok je medijana treceg najskupljeg (Insurer_J) €82.20. Ovo znaci da je Insurer_K skupo za SVE profile koje prihvata — nema jeftinih segmenata.

![Distribucija cena](../figures/insurer_k/01_price_distribution.png)

### Pozicija na trzistu

Insurer_K je drugi najskuplji sa prosecnom devijacijom od **+22.00%** i medijalnom od **+19.41%**. Razlika izmedju prosecne i medijalne devijacije je relativno mala (~2.6 pp) — precenjenost je konzistentna kroz celu distribuciju, ne samo u repovima.

Insurer_K vs Insurer_H:
- Insurer_H: +39.48% prosecno ali samo 21% pokrivenost (mali, selektivan)
- Insurer_K: +22.00% prosecno ali 66.1% pokrivenost (veliki trzisni igrac)

Insurer_K je problematicniji: skupo i za veliki deo trzista, ne samo za nicu. Sa 357,687 ponuda, Insurer_K je skupo za znacajan broj klijenata koji potencijalno imaju bolje alternative.

![Pozicija na trzistu](../figures/insurer_k/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_K | Trzisni prosek |
|---|---|---|
| Limited casco | 36.6% | 44.0% |
| **MTPL** | **35.1%** | 25.7% |
| Casco | 28.3% | 30.3% |

**Ovo je kljucni paradoks Insurer_K.** Drugi najskuplji osiguravac ima:
- **MTPL: 35.1%** — drugi najvisi na trzistu (posle Insurer_H sa 54.4%), za 9.4 pp iznad proseka
- **Limited casco: 36.6%** — za 7.4 pp ispod trzisnog proseka
- **Casco: 28.3%** — blizu proseka

Insurer_K je **skupo MTPL osiguranje** — naplacuje +22% iznad proseka za obavezno minimalno osiguranje. Ovo je izuzetno necompetitivno i tezko objasnjivo iskljucivo aktuarskim razlozima.

Zasto bi neko platio skupo obavezno osiguranje ako moze otici kod Insurer_G (jeftiniji, specijalist za MTPL) ili Insurer_A (jeftiniji, sira pokrivenost)? Odgovor verovatno lezi u distribuciji i inerciji klijenata.

![Tip pokrivenosti](../figures/insurer_k/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_K | Trzisni prosek |
|---|---|---|
| 18-25 | 33.4% | ~32% |
| 26-35 | 25.4% | ~27% |
| 36-45 | 16.3% | ~16% |
| 46-55 | 11.9% | — |
| 56-65 | 8.1% | — |
| 65+ | 5.0% | — |

Starosni profil Insurer_K je gotovo identicnI trzisnom proseku — nema znacajnih odstupanja. Insurer_K nema specijalizovanu demografiju: ni mladi ni stari, ni premium ni budget.

Ovaj neutralan starosni profil kombinovan sa skupim cenama sugerise da Insurer_K ne selektuje po starosti — prihvata sve demografije ali naplacuje sistematski vise. Ovo je konzistentno sa teorijom "klijenti koji ne menjaju osiguravaca" (sticky klientela).

![Starosni profil kupaca](../figures/insurer_k/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_K primenjuje popust od **-4.432 EUR po godini bez stete** — **drugi najjaci bonus-malus sistem na trzistu** (posle Insurer_H sa -6.158). Ovo je znacajno vise od trzisnog proseka (~-3 EUR/godini).

Jak CFY sistem je oroze konkurentnosti: klijent sa 10+ godina bez stete moze dobiti znacajno nizu cenu kod Insurer_K. Na primer, 10 godina bez stete ushTedi ~€44.3/god — to je konkretan benefit koji moze kompenzovati visoku baznu cenu.

Ovo je verovatno primarni retencioni mehanizam Insurer_K: klijenti koji su dugo bez steta imaju akumulirane popuste koji ih drze kod osiguravaca. Napustanje znaci gubitak tog benefita.

![Bezstetetne godine vs cena](../figures/insurer_k/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_K naplacuje **+0.404 EUR na svakih 1,000 EUR vrednosti vozila** — relativno slab efekat, ispod trzisnog proseka. Razlika izmedju vozila od €10,000 i €50,000 iznosi samo ~€16 godisnje.

Slab efekat vrednosti vozila je konzistentan sa visokim MTPL udelom: MTPL premija ne zavisi direktno od vrednosti sopstvenog vozila. Insurer_K cini se da premijum bazira vise na vozacu (CFY) nego na vozilu (vrednost).

![Vrednost vozila vs cena](../figures/insurer_k/05_vehicle_value_vs_price.png)

### Starost vozila

Standardni efekti, posebno za kasko segment.

![Starost vozila vs cena](../figures/insurer_k/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Standardna korelacija — visi kriminalitet znaci visu premiju.

![Kriminalitet vs cena](../figures/insurer_k/09_crime_vs_price.png)

### Urbana kategorija

Neutralan starosni i pokrivenosni profil sugeriSe da Insurer_K nije geografski fokusiran.

![Urbana kategorija](../figures/insurer_k/10_urban_category.png)

### Tip goriva

Neutralan miks po tipu goriva, blizak trzisnom proseku.

![Tip goriva](../figures/insurer_k/11_fuel_type.png)

---

## 4. Fransiza

Insurer_K ima srednju fransizu od **€10.92** i medijanu od **€0.00** — nulta fransiza za vecinu klijenata, ali nesto visu srednju vrednost od Insurer_D (€0.67) i Insurer_G (nulta).

Nulta fransiza medijana kombinovana sa visokim baznim cenama (+22%) je distinktivna kombinacija. Insurer_K ne kompenzuje visoke cene niskim franSizama — naplacuje skupo i nudi nultu fransizu. Ovo moze biti marketinski argument: "sve u ceni, nema iznenadenja".

![Fransiza](../figures/insurer_k/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_K ima jedinstven profil koji je tezak za pozicioniranje:
- **Cena**: €124.02 srednja — NAJSKUPLJI apsolutno
- **Devijacija**: +22.00% — drugi najskuplji (posle H)
- **MTPL udeo**: 35.1% — drugi najvisi (posle H sa 54.4%)
- **CFY**: -4.432 EUR/godini — drugi najjaci (posle H)
- **Vrednost vozila**: +0.404 — relativno slab
- **Starosni profil**: neutralan, blizak trzisnom proseku

![Poredenje sa konkurentima](../figures/insurer_k/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_K je enigmaticni, skupo pozicionirani osiguravac sa 66.1% trzisnog prisustva. Sa najvisim apsolutnim cenama (srednja €124.02) i sistematski +22% iznad trzisnog proseka, uz neutralan starosni profil i visok MTPL udeo (35.1%), Insurer_K naplacuje premium bez jasne vrednosne prednosti. Jak CFY sistem (-4.432 EUR/godini) je verovatno primarni retencioni mehanizam koji spreCava odlazak klijenata koji su akumulirali popuste.

### Zasto biraju te korisnike?

Insurer_K nema jasnu selekcijsku logiku po starosti ili tipu pokrivenosti — prihvata sirokogrupu klijenata. Klijenti koji su kod Insurer_K verovatno su ili: (1) zadrzani kroz akumulirane CFY popuste; (2) doci kroz distribucione kanale gde Insurer_K ima poziciju; (3) nisu aktivno uporedivali cene. Visok MTPL udeo uz skuplje cene sugeriSe da ova grupa ne istrazuje alternativu.

### Zasto su cene takve?

Insurer_K mozda ima vise operativne troskove, skuplje distribucione kanale (posrednici, agenti), ili jednostavno nema pritisakljucnje konkurencije u svom segmentu. Jak CFY sistem je racionalan: nagradi klijente koji ostaju, ali pocetna cena za nove klijente je visoka. Slab efekat vrednosti vozila (+0.404) znaci da nije premium po vozilu vec premium po... brendu ili distribuciji.

### Kljucni faktori cena (rangirani)

1. **Bezstetetne godine** (-4.432 EUR/godini) — DOMINANTAN retencioni faktor
2. **Tip pokrivenosti** — visok MTPL udeo ali skuplje naplacan
3. **Starost vozaca** — neutralan efekat, blizak proseku
4. **Lokacija** — standardni faktor
5. **Vrednost vozila** (+0.404 EUR/1,000 EUR) — slab efekat

### Snage i slabosti

| | |
|---|---|
| **Snage** | Drugi najjaci CFY sistem (-4.432) — jak retencioni mehanizam; Visoka trzisna pokrivenost (66.1%) uprkos skupim cenama; Nulta fransiza medijana — marketinski atraktivno |
| **Slabosti** | Najskuplji apsolutno (srednja €124.02) bez jasne vrednosne prednosti; Visok MTPL udeo (+22% cena) je nekonkurentna kombinacija; Neutralan profil — nema jasnu nicu, ranjiv na price comparison; Rast prisustva price-comparison sajtova direktno ugrozava model |

---
*Analiza zasnovana na 357,687 ponuda iz block1_train skupa podataka.*
