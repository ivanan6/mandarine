# Insurer_C — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 79.6% (431,011 od 541,292 ponuda) |
| Srednja cena | €89.32 |
| Medijana cene | €70.84 |
| Raspon cena | €12.16 – €1,095.15 |
| Pozicija na trzistu | -6.88% ispod trzisnog proseka |
| Fransiza (medijana) | €135.00 |
| Strategija | Konzistentan sub-trzisni igrac koji cilja zrelijeg klijenta — nize cene od proseka, najjaci uticaj vrednosti vozila na trzistu, preferira middle-market kasko segment. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Distribucija Insurer_C ima relativno malu razliku izmedju srednje vrednosti (€89.32) i medijane (€70.84) — razlika od ~€18.5 je manja nego kod Insurer_A (€29) ili Insurer_B (€23). Standardna devijacija od **€62.88 je jedna od najnizih na trzistu**, sto znaci da su cene Insurer_C najkompaktnije i najpredvidljivije medu glavnim osiguravacima.

Maksimalna cena od €1,095.15 je konzervativna — Insurer_C ocito ogranicava gornji kraj rizika. Ovo u kombinaciji sa niskom standardnom devijacijom sugerise da je Insurer_C selektivan u preuzimanju ekstremnih rizika, a kada uzima standardne profile, nudi stabilno niske cene.

Srednja cena od €89.32 je treca najniza na trzistu (posle Insurer_G sa €84.51 i Insurer_A sa €96.89 ali Insurer_A je skup zbog desnog repa, pa je Insurer_C cenovno povoljniji za tipicne profile).

![Distribucija cena](../figures/insurer_c/01_price_distribution.png)

### Pozicija na trzistu

Insurer_C je konzistentno ispod trzisnog proseka sa prosecnom devijacijom od **-6.88%** i medijalnom od **-7.54%**. Dosledno negativne obe vrednosti znace stabilnu jeftiniju poziciju za sve tipove klijenata.

Ovo je umerenije od Insurer_A ali znacajno ispod neutralnog. Insurer_C je "solidna alternativa" — nije tako dramaticno jeftin kao Insurer_A, ali nudi predvidljive niske cene sa manjom varijansom.

Visoka korelacija cena sa Insurer_A (0.935) i Insurer_D (0.93+) sugerise da sva tri osiguravaca koriste slicnu logiku cenovnih faktora, ali Insurer_C primenjuje sistematsko snizenje od ~7%.

![Pozicija na trzistu](../figures/insurer_c/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_C | Trzisni prosek |
|---|---|---|
| Limited casco | 44.7% | 44.0% |
| Casco | 32.5% | 30.3% |
| MTPL | 22.8% | 25.7% |

Insurer_C ima **najnize ucesce MTPL** od svih prvih pet osiguravaca (22.8% vs 25.7% prosek) i natprosecno ucesce kasko (32.5% vs 30.3%). Ovo je jasan signal: Insurer_C preferira klijente koji kupuju kompletno osiguranje, a ne samo obavezno. MTPL klijenti su generalno manje profitabilni i osetljiviji na cenu, pa manji udeo MTPL govori o svesnoj selekciji.

Visok limited_casco (44.7%) je takodjer iznad proseka — kombinovano, Insurer_C jasno favorizuje klijente koji zele visu zastitu.

![Tip pokrivenosti](../figures/insurer_c/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_C | Trzisni prosek |
|---|---|---|
| 18-25 | **27.5%** | ~32% |
| 26-35 | 28.1% | ~27% |
| 36-45 | 17.4% | ~16% |
| 46-55 | 12.9% | — |
| 56-65 | 8.6% | — |
| 65+ | 5.5% | — |

Ovo je jedna od najznacajnijih razlika Insurer_C od trzista: ucesce grupe 18-25 je samo **27.5%** — daleko ispod trzisnog proseka od ~32%. Istovremeno, grupestarosti 26-35, 36-45 i 46-55 su sve iznad proseka.

Insurer_C svesno ili efektivno privlaci zrelijeg klijenta. Mladi vozaci (18-25) su staticki najrizicnija kategorija, a njihov nizak udeo kod Insurer_C govori o disciplinovanijoj selekciji rizika. Zreliji klijenti (26-55) su profitabilniji: placaju vece premije za kasko ali imaju manje steta.

Ovo je konzistentno sa navedenim: nizak MTPL udeo + visos kasko udeo + zreliji klijenti = fokus na profitabilni middle-market.

![Starosni profil kupaca](../figures/insurer_c/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_C primenjuje popust od **-2.604 EUR po godini bez stete** — ispod trzisnog proseka od ~-3 EUR/godini. Slicno Insurer_A, Insurer_C ne nagradjuje agresivno lojalnost. Ovo je iznenadujuce za osiguravaca koji cilja zrelijeg klijenta sa boljom istorijom voznje.

Moguce objasnjenje: Insurer_C vec sistemski naplacuje nize premije, pa mu nije potreban agresivan CFY sistem kao instrument privlacenja — cena je vec atraktivna.

![Bezstetetne godine vs cena](../figures/insurer_c/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_C naplacuje **+0.972 EUR na svakih 1,000 EUR vrednosti vozila** — **NAJJACI efekat vrednosti vozila na trzistu**. Razlika izmedju vozila od €10,000 i €50,000 prevodi se u povecanje premije od ~€39 godisnje.

Ovaj najjaci vrednosni faktor govori da Insurer_C agresivno ceni rizik skupih vozila. Kombinovano sa visokim kasko udelom, ovo je konzistentno: Insurer_C privlaci kasko klijente ali jasno naplacuje vrednost vozila kao kljucni riziko faktor.

Vlasnici jeftinijih vozila dobijaju od Insurer_C relativno povoljne ponude, dok vlasnici skupih vozila placaju vise nego kod vecine konkurenata.

![Vrednost vozila vs cena](../figures/insurer_c/05_vehicle_value_vs_price.png)

### Starost vozila

Inverzna veza za kasko — starija vozila imaju nizu vrednost i nize kasko premije.

![Starost vozila vs cena](../figures/insurer_c/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Standardna pozitivna korelacija sa stopom kriminaliteta, posebno relevantna za kasko segment.

![Kriminalitet vs cena](../figures/insurer_c/09_crime_vs_price.png)

### Urbana kategorija

Urbane sredine nose visu premiju.

![Urbana kategorija](../figures/insurer_c/10_urban_category.png)

### Tip goriva

Elektricna i hibridna vozila sa visokim vrednostima nose vise premije usled jakog efekta vrednosti vozila kod Insurer_C.

![Tip goriva](../figures/insurer_c/11_fuel_type.png)

---

## 4. Fransiza

Insurer_C ima srednju fransizu od **€104.22** i medijanu od **€135.00** — jedinu medijanu ispod €150 medu prvih pet osiguravaca. Insurer_C dakle nudi nesto nizi prosecni doprinos klijenta u slucaju stete.

Medijana od €135 vs €150 kod Insurer_A i Insurer_B nije dramaticna razlika, ali u kombinaciji sa niZim cenama daje Insurer_C bolji sveukupni deal za klijenta srednje klase koji kupuje kasko: jeftinija premija i neza fransiza.

Niza fransiza moze biti svestan instrument privlacenja zrelijih klijenata koji traze kompletnu pokrivenost — oni su manje osetljivi na mesecnu premiju a vise cene pokrivenost bez velikog sopstvenog uceSTa.

![Fransiza](../figures/insurer_c/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_C se pozicionira izmedju jeftinih masa-trzisnih igracca (A, G) i neutralnih (B, D):
- **Cena**: -6.88% ispod proseka — jeftiniji od B i D, skuplji od A i G
- **Std devijacija**: €62.88 — najkompaktnija distribucija
- **Maks. cena**: €1,095 — konzervativna gornja granica
- **Vrednost vozila**: +0.972 — najjaci faktor na trzistu
- **Fransiza medijana**: €135 — niza od konkurencije

![Poredenje sa konkurentima](../figures/insurer_c/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_C je fokusiran, disciplinovan igrac koji ceni stabilnost nad volumenom. Sa 79.6% pokrivenoscu i konzistentnim cenama ~7% ispod trzisnog proseka, privlaci zrelijeg klijenta koji kupuje kasko ili limited_casco. Niska standardna devijacija (€62.88) i konzervativna gornja granica (€1,095) govore da Insurer_C bira rizike pazljivo.

### Zasto biraju te korisnike?

Insurer_C efektivno odbija (ili nudi losije cene za) mlade vozace (18-25 samo 27.5%) i klijente koji traze samo MTPL (22.8%). Cilja profitabilni srednji segment: vozaci 26-55 sa kasko pokrivenoscu i vozilima srednje do visoke vrednosti.

### Zasto su cene takve?

Sistematsko snizenje od ~7% od trzisnog proseka je strateska odluka da se bude jeftiniji od vecine konkurenata bez ekstremnog dumpinga kao Insurer_A. Najjaci efekat vrednosti vozila (+0.972) obezbeduje da skuplja vozila nose adekvatno vise premije — Insurer_C ne subvencionise rizik skupih vozila.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — bazni faktor, nisko MTPL
2. **Vrednost vozila** (+0.972 EUR/1,000 EUR) — NAJJACI na trzistu
3. **Starost vozaca** — mladi vozaci relativno skuplje
4. **Bezstetetne godine** (-2.604 EUR/godini) — blago ispod proseka
5. **Lokacija/kriminalitet** — standardni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Najkompaktnija distribucija cena — visoka predvidljivost (std €62.88); Konzistentno jeftiniji od proseka (-6.88%); Profitabilan miks klijenata (zreliji, kasko fokus); Najjaci faktor vrednosti vozila — pravicno naplacuje rizik |
| **Slabosti** | Slab CFY sistem (-2.604) — ne nagradjuje agresivno lojalnost; Nizak udeo mladih vozaca (27.5%) ogranicava obim; Konservativna gornja granica (€1,095) — propusta neke profitabilne rizicne profile |

---
*Analiza zasnovana na 431,011 ponuda iz block1_train skupa podataka.*
