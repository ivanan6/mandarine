# Insurer_H — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | **21.0%** (113,403 od 541,292 ponuda) |
| Srednja cena | €116.09 |
| Medijana cene | €92.44 |
| Raspon cena | €15.20 – €995.96 |
| Pozicija na trzistu | **+39.48% iznad trzisnog proseka** |
| Fransiza (medijana) | €0.00 |
| Strategija | Najselektivniji i najskuplji osiguravac — nulta pokrivenost izvan segmenta mladih vozaca (87.6% ispod 35), MTPL dominantno, nulta fransiza, i najjaci bonus-malus sistem na trzistu. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Insurer_H ima izrazenu asimetriju udesno: razlika izmedju srednje vrednosti (€116.09) i medijane (€92.44) je ~€23.6. Standardna devijacija od €75.96 je umerena. Maksimalna cena od €995.96 je konzervativna gornja granica (ispod €1,000) — Insurer_H ne prihvata ekstremno visokorizicne profile.

Medijana od €92.44 je **treCA NAJVISA na trzistu** (posle Insurer_K €97.14 i Insurer_J €82.20), sto znaci da cak i tipicni klijent Insurer_H placa znacajno vise od trzisnog proseka.

Visoka bazna cena uz ogranicenu pokrivenost (21%) govori jasno: Insurer_H je nisa, skupo, precizno targetiran igrac — ne trzi se na veliku klijentelu.

![Distribucija cena](../figures/insurer_h/01_price_distribution.png)

### Pozicija na trzistu

Insurer_H je apsolutni lider u precenjenosti: prosecna devijacija od **+39.48%** i medijalna od **+24.54%** su daleko najvece na trzistu. Drugi "najskuplji" (Insurer_K) je na +22.00% prosecno.

Razlika izmedju prosecne (+39.48%) i medijalne (+24.54%) devijacije je velika — Insurer_H je izuzetno skupo za visokorizicne profila (rep distribucije) ali i znacajno skuplje za tipicnog klijenta (+24.54% medijalna).

Za klijenta koji je primio ponudu Insurer_H, ona je prosecno 39.5% skuplja od onoga sto bi platio kao trzisni prosek. Ovo je dramatican signal.

![Pozicija na trzistu](../figures/insurer_h/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_H | Trzisni prosek |
|---|---|---|
| **MTPL** | **54.4%** | 25.7% |
| Limited casco | 39.2% | 44.0% |
| Casco | **6.4%** | 30.3% |

**Ovo je najisupadljiviji trend u analizi.** Insurer_H ima:
- **MTPL: 54.4%** — duplo visi od trzisnog proseka (25.7%), NAJVISIH na trzistu
- **Casco: samo 6.4%** — gotovo nema kasko klijenata (trzisni prosek 30.3%)

Insurer_H je gotovo ekskluzivni **MTPL osiguravac** koji naplaCuje visoke premije za najosnovniju mogucu pokrivenost.

Pitanje je: zasto bi neko platio +39.5% iznad trzisnog proseka za MTPL koji je jeftiniji kod svakog konkurenta? Odgovor lezi u starosnom profilu — videti sledeci odeljak.

Gotovo odsustvo kasko (6.4%) je konzistentno sa profilom klijenata — mladi vozaci u startu kupuju obavezno osiguranje, a Insurer_H im naplacuje premium za to.

![Tip pokrivenosti](../figures/insurer_h/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_H | Trzisni prosek |
|---|---|---|
| 18-25 | **38.4%** | ~32% |
| **26-35** | **49.2%** | ~27% |
| 36-45 | 7.8% | ~16% |
| 46-55 | 2.4% | — |
| 56-65 | 1.5% | — |
| 65+ | 0.7% | — |

**OVO JE NAJEKSTREMNIJI STAROSNI PROFIL NA TRZISTU.**

Insurer_H ima **87.6% klijenata mladjih od 35 godina**:
- 26-35: **49.2%** — gotovo duplo vise od trzisnog proseka (~27%)
- 18-25: 38.4% — iznad proseka
- 36-45: samo 7.8% (vs ~16% prosek)
- 46+: samo 4.6% kombinovano (vs ~30%+ trzisni prosek)

Insurer_H gotovo iskljucivo opsluzuje vozace od 18-35 godina. Ovo je demografija sa:
- Najvisim rizikom steta
- Najmanjim iskustvom
- Najvecom osetljivoscu na cenu (ali Insurer_H ih ipak skuplje naplacuje)
- Najvecim koristScenjem MTPL (ne kupuju kasko za stara vozila)

Paradoks: najrizicnija demografija dobija skuplje MTPL. Razlog moze biti da mladi vozaci imaju manje opcija (nema dugacke istorije voznje za dobru cenu), nemaju veliku pogadjacku moc, ili Insurer_H ima monopol u odredjenom distribucijskom kanalu za mlade.

![Starosni profil kupaca](../figures/insurer_h/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_H primenjuje popust od **-6.158 EUR po godini bez stete** — **NAJJACI bonus-malus sistem na celom trzistu**, gotovo duplo od trzisnog proseka (~-3 EUR/godini). Sledeci najjaci je Insurer_K (-4.432).

Ovo je kljucni mehanizam: mladi vozac (18-25) ima malo ili nikakvu bezstetetnu istoriju, sto znaci da placa punu, skupu premiju. Ali Insurer_H ga drzi u sistemu nagraDjujuci eksponencijalno jak CFY popust — svake godine bez stete, cena pada za €6.16. Ako vozac ostane 5 godina, usStedi ~€30.8/god vs nova polica.

Ovo je retencioni instrument: visoka pocetna cena + agresivno nagradjivanje bezstetetnosti = vezivanje klijenta za Insurer_H tokom godina.

![Bezstetetne godine vs cena](../figures/insurer_h/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_H naplacuje **+1.012 EUR na svakih 1,000 EUR vrednosti vozila** — visok efekat, drugi na trzistu (posle Insurer_J +1.481). Iznenadujuci nalaz za osiguravaca koji gotovo nema kasko klijenata (6.4% kasko).

Moguce objasnjenje: mladi vozaci (86.7% ispod 35) koji kupuju limited_casco ili kasko za skuplja vozila naplacuju se agresivno. Insurer_H moze "puniti" vrednost vozila kao proxy za bogatstvo klijenta — skuplje vozilo = klijent koji moze platiti visu premiju.

![Vrednost vozila vs cena](../figures/insurer_h/05_vehicle_value_vs_price.png)

### Starost vozila

Inverzna veza — mladi vozaci cesto voze jeftinija starija vozila (niza kasko premija), ali MTPL ne zavisi od starosti vozila.

![Starost vozila vs cena](../figures/insurer_h/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Mladi vozaci su cesto urbani, sto moze rezultovati specificnim geografskim profilom.

![Kriminalitet vs cena](../figures/insurer_h/09_crime_vs_price.png)

### Urbana kategorija

Dominantno mlada, urbana baza klijenata.

![Urbana kategorija](../figures/insurer_h/10_urban_category.png)

### Tip goriva

Mladi vozaci uglavnom voze starija benzinska ili dizel vozila.

![Tip goriva](../figures/insurer_h/11_fuel_type.png)

---

## 4. Fransiza

Insurer_H ima srednju fransizu od **€6.39** i medijanu od **€0.00** — nulta fransiza slicno Insurer_D, Insurer_F i Insurer_G.

Nulta fransiza za mlade MTPL klijente je marketinski argument: "ne placas nista extra ako dodje do stete". U kombinaciji sa visokim baznim cenama (+39.5% iznad proseka), ovo je strategija "visi bazni trosak ali bez iznenadenja". Psihol.oski privlacno za mlade koji se boje "skrivenih troskova".

Alternativna interpretacija: nulta fransiza na MTPL je standardna — MTPL ne odnosi se na sopstveno vozilo pa nema tipicne franSize kao kasko.

![Fransiza](../figures/insurer_h/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_H je najekstremniji igrac na trzistu:
- **Pokrivenost**: 21.0% — NAJNIZA na trzistu
- **Devijacija**: +39.48% — NAJSKUPLJA pozicija
- **MTPL udeo**: 54.4% — NAJVISIH na trzistu
- **Kasko udeo**: 6.4% — NAJNIZA na trzistu
- **Mladi vozaci**: 87.6% ispod 35 — NAJMLADI portfolio
- **CFY osetljivost**: -6.158 EUR/godini — NAJJACI bonus-malus

![Poredenje sa konkurentima](../figures/insurer_h/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_H je najspecijalizovaniji i najparadoksalniji osiguravac na trzistu. Sa samo 21% pokrivenoscu, gotovo iskljucivim fokusom na mlade vozace 18-35 (87.6%), dominantnim MTPL miksom (54.4%), i cenama +39.5% iznad trzisnog proseka, Insurer_H naplacuje premium tamo gde bi ocekivali discount. Jedino objasnjenje je distribucioni monopol (npr. auto-dealeri, online kanali za mlade) ili captive baza klijenata koja ne istrazuje trziste.

### Zasto biraju te korisnike?

Insurer_H ne bira — privlaci mlade vozace koji mozda nemaju pristup boljim alternativama, ili dolaze kroz specifican distribucioni kanal (auto-loan, mladi korisnici odredjene banke, itd.). Izostanak starijih vozaca (samo 4.6% iznad 45) nije slucajan — Insurer_H ili ne cilja tu grupu ili nudi lose uslove za nju.

### Zasto su cene takve?

Visoke cene su delom objasnjene visokim rizikom mladih vozaca (statisticki najrizicniji segment), ali razlika od +39.5% je prevelika da bude samo aktuarska — postoji i premija za distribucioni kanal ili nedostatak konkurencije u segmentu. Najjaci CFY sistem (-6.158) je retencioni mehanizam koji drzi klijenta godinama uprkos visokim pocetnim cenama.

### Kljucni faktori cena (rangirani)

1. **Bezstetetne godine** (-6.158 EUR/godini) — DOMINANTAN faktor, daleko najjaci na trzistu
2. **Starost vozaca** — mladi vozaci sistematski skuplje
3. **Tip pokrivenosti** — MTPL dominira, kasko je gotovo odsutan
4. **Vrednost vozila** (+1.012 EUR/1,000 EUR) — visok efekat
5. **Lokacija** — sekundarni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Jak retencioni mehanizam (CFY -6.158) — klijenti se vezuju godinama; Specijalizovana nisa sa malo direktne konkurencije u mladom MTPL segmentu; Nulta fransiza kao marketinski argument za mlade |
| **Slabosti** | Najskuplja pozicija na trzistu (+39.48%) — ranjiv na price comparison sajtove; Ekstremno uzak segment (samo 21% trzista, 87.6% mladi); Gotovo nema kasko prihoda (6.4%) — niska margina diversifikacije; Strukturno ranjiv kako klijenti stare i prelaze kod jeftinijih osiguravaca |

---
*Analiza zasnovana na 113,403 ponuda iz block1_train skupa podataka.*
