# Insurer_E — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 74.4% (402,556 od 541,292 ponuda) |
| Srednja cena | €115.72 |
| Medijana cene | €90.29 |
| Raspon cena | €15.55 – €2,283.81 |
| Pozicija na trzistu | +16.34% iznad trzisnog proseka |
| Fransiza (medijana) | €150.00 |
| Strategija | Izrazito skupi osiguravac koji sistematski naplaCuje vise od trzisnog proseka, sa neobicno visokim udelom MTPL — naplacuje premium za jednostavnije pokrivenosti, a ima jaki bonus-malus sistem. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_E ima jednu od najizrazitijih asimetrija udesno na trzistu. Razlika izmedju srednje vrednosti (€115.72) i medijane (€90.29) iznosi ~€25.4. Standardna devijacija od **€88.18** je visoka i kombinovana sa maksimalnom cenom od **€2,283.81** (druga najvisa na trzistu, posle Insurer_A) ukazuje na siroku distribuciju sa dugim desnim repom.

Medijana od €90.29 je daleko iznad medijana vecine konkurenata (Insurer_A: €67.80, Insurer_C: €70.84, Insurer_G: €70.35). Cak i "tipicni" klijent Insurer_E placa vise nego tipicni klijent jeftinijih osiguravaca. Ovo nije samo posledica visokog repa — Insurer_E je sistematski skuplji kroz celu distribuciju.

Visoka maksimalna cena (€2,283) sugerise da Insurer_E prihvata visokorizicne profile, ali ih naplacuje agresivno.

![Distribucija cena](../figures/insurer_e/01_price_distribution.png)

### Pozicija na trzistu

Insurer_E je sistematski skuplji od trzisnog proseka sa prosecnom devijacijom od **+16.34%** i medijalnom od **+12.62%**. Ovo znaci da je skuplji od proseka i na sredini distribucije i u repovima — nije samo skupi za rizicne profile, vec za sve.

Insurer_E je treci najskuplji osiguravac na trzistu:
1. Insurer_H: +39.48%
2. Insurer_K: +22.00%
3. **Insurer_E: +16.34%**

Cinjenica da je Insurer_E skuplji uz 74.4% pokrivenost (znacajna trziSna prisutnost) sugerise da ili ima lojalnu bazu klijenata koji ne menjaju osiguravaca, ili specificne segmente gde je konkurencija slaba.

Manja razlika izmedju prosecnog (+16.34%) i medijalnog (+12.62%) odstupanja govori da je precenjenost konzistentna — nije samo u repovima.

![Pozicija na trzistu](../figures/insurer_e/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_E | Trzisni prosek |
|---|---|---|
| Limited casco | 43.6% | 44.0% |
| **MTPL** | **30.8%** | 25.7% |
| Casco | 25.6% | 30.3% |

**Ovo je jedan od najupadljivijih nalaza analize.** Insurer_E ima:
- **Najvisiji udeo MTPL (30.8%)** medu prvih osam osiguravaca — za 5 procentnih poena iznad trzisnog proseka
- **Najnizi udeo kasko (25.6%)** medu prvih osam — za 4.7 pp ispod trzisnog proseka

MTPL je obavezno, minimalno, najjeftinije osiguranje. Ipak, Insurer_E ga naplacuje skuplje od proseka (ukupno +16.34%). Ovo je paradoks: skupi osiguravac sa visokim udelom jeftinijeg proizvoda.

Moguce objasnjenje: Insurer_E je po defaultu skupiji za sve, ali MTPL klijenti teze nemaju alternativu (obavezno je kupiti) ili ih Insurer_E zadrzava inercijom/loyalnoscu. Kasko klijenti su iskusniji u trazenju boljih ponuda i cesce prelaze jeftinijem osiguravacu.

![Tip pokrivenosti](../figures/insurer_e/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_E | Trzisni prosek |
|---|---|---|
| 18-25 | 33.1% | ~32% |
| 26-35 | 27.9% | ~27% |
| 36-45 | 15.3% | ~16% |
| 46-55 | 11.2% | — |
| 56-65 | 7.6% | — |
| 65+ | 4.8% | — |

Starosni profil Insurer_E je gotovo identican trzisnom proseku. Nema znacajnih odstupanja ni u jednoj starosnoj grupi. Ovo sugerise da Insurer_E ne selektuje po starosti — privlaci (ili zadrzava) klijente svih starosnih grupa.

Ovo je neobicno za skupog osiguravaca — ocekivali bismo da skupi osiguravac ili cilja zrelijeg/bogatijeg klijenta ili mladog klijenta sa malo alternativa. Neutralan profil moze ukazivati na klijente koji ostaju kod Insurer_E iz inercije, bez aktivnog pretrazivanja trzista.

![Starosni profil kupaca](../figures/insurer_e/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_E primenjuje popust od **-3.645 EUR po godini bez stete** — jedan od jacih na trzistu, bolji od Insurer_A (-2.37), Insurer_B (-3.52) i Insurer_C (-2.60). Samo Insurer_H (-6.16) i Insurer_K (-4.43) imaju jacI bonus-malus sistem.

Jak CFY sistem kombinovan sa visokim baznim cenama znaci da se moze postici relativno dobra cena ako klijent ima odlicnu vozacku istoriju — ali pocetna baza je skuplja. Na primer: vozac bez steta 10 godina stedI ~€36.5/god kod Insurer_E, ali ako pocinje od vise bazne cene, i dalje placa vise od konkurencije.

Ovo sugerise da Insurer_E zeli da nagradi dobar rizik ali nije efikasan u privlacenju tog segmenta zbog visokih baznih cena.

![Bezstetetne godine vs cena](../figures/insurer_e/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_E naplacuje **+0.696 EUR na svakih 1,000 EUR vrednosti vozila** — umeren, ispod trzisnog proseka. Razlika izmedju vozila od €10,000 i €50,000 iznosi ~€28 godisnje. Srednji efekat vrednosti vozila je konzistentan sa niskim udelom kasko pokrivenosti.

![Vrednost vozila vs cena](../figures/insurer_e/05_vehicle_value_vs_price.png)

### Starost vozila

Standardna inverzna veza za kasko. Starija vozila nose nize premije.

![Starost vozila vs cena](../figures/insurer_e/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Standardna pozitivna korelacija sa stopom kriminaliteta.

![Kriminalitet vs cena](../figures/insurer_e/09_crime_vs_price.png)

### Urbana kategorija

Urbane sredine generisu vise premije.

![Urbana kategorija](../figures/insurer_e/10_urban_category.png)

### Tip goriva

Razlike po gorivu odrazavaju vrednost vozila i specificne rizike kategorije.

![Tip goriva](../figures/insurer_e/11_fuel_type.png)

---

## 4. Fransiza

Insurer_E ima srednju fransizu od **€85.70** i medijanu od **€150.00**. Medijana od €150 je ista kao kod Insurer_A i Insurer_B, ali srednja vrednost od €85.70 je niza — sto znaci da ima vise klijenata sa niskom ili nultom franSizom nego Insurer_A (srednja €116.28).

Kombinacija standardne franSize (€150) i visokih cena je neobicna. Insurer_E ne nudi "popust kroz franSizu" kao diferencijator — niti je cena niska niti je fransiza posebno niska. To govori da Insurer_E nije kompetitivan po "value" dimenziji.

![Fransiza](../figures/insurer_e/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_E je izraziti outlier po skupocI:
- **Cena**: +16.34% iznad proseka — skupo za sve segmente
- **MTPL udeo**: 30.8% — visok za skupog osiguravaca
- **Kasko udeo**: 25.6% — nizak
- **CFY**: -3.645 EUR/godini — jaci od vecine
- **Maks. cena**: €2,283.81 — druga najvisa

![Poredenje sa konkurentima](../figures/insurer_e/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_E je enigmaticni skupi igrac na trzistu. Sa 74.4% pokrivenoscu i cenama konzistentno +16% iznad proseka, ne nudi jasnu vrednosnu prednost ni po ceni ni po pokrivenosti ni po niskoj fransizi. Visok udeo MTPL (30.8%) sugerise da zadrzava klijente koji ne istrazuju trziste — "sticky" klijentela koja ostaje iz navike.

### Zasto biraju te korisnike?

Insurer_E ne selektuje aktivno po starosti ni po tipu pokrivenosti na neobican nacin. Neutralan starosni profil i visok MTPL udeo sugerisu da Insurer_E ima znacajan udeo klijenata koji automatski obnavljaju policu bez uporedjivanja cena — lojalnost iz inercije, a ne iz svesnog izbora.

### Zasto su cene takve?

Postoji nekoliko mogucih objasnjenja za visoke cene: (1) Insurer_E moze biti regionalni igrac u podrucjima sa nizom konkurencijom; (2) moze imati istorijsku bazu klijenata koja se ne prebacuje; (3) moze plasirati skuplje usluge/brend. Jak CFY sistem (-3.645) sugeriSe da aktivno pokusava da nagradi dobre klijente, ali visoka bazna cena ostaje problem.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — bazni faktor
2. **Bezstetetne godine** (-3.645 EUR/godini) — jedan od jacih na trzistu
3. **Starost vozaca** — standardni faktor
4. **Vrednost vozila** (+0.696 EUR/1,000 EUR) — umeren efekat
5. **Lokacija** — standardni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Jak CFY sistem nagradjuje dobre vozace; Prisutan na 74.4% trzista; Visoka maksimalna cena (€2,283) — prihvata rizicne profile |
| **Slabosti** | Sistematski +16.34% skuplji od proseka bez jasne vrednosne prednosti; Visok MTPL udeo uz skuplje cene — strukturalni problem; Nizak kasko udeo (25.6%) ogranicava profitabilnost; Rizik gubitka klijenata koji pocnu uporedjivati cene |

---
*Analiza zasnovana na 402,556 ponuda iz block1_train skupa podataka.*
