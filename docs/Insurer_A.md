# Insurer_A — Detaljna Analiza

## Brzi pregled

| Metrika | Vrednost |
|---|---|
| Pokrivenost trzista | 97.4% (527,372 od 541,292 ponuda) |
| Srednja cena | €96.89 |
| Medijana cene | €67.80 |
| Raspon cena | €12.33 – €4,370.41 |
| Pozicija na trzistu | -21.48% ispod trzisnog proseka |
| Fransiza (medijana) | €150.00 |
| Strategija | Agresivni volumenski igrac — najjeftiniji na trzistu, prihvata sve profile i naplacuje rizik kroz visoke fransize i premije za outliere. |

---

## 1. Cenovne karakteristike

### Distribucija cena

Distribucija cena Insurer_A pokazuje izrazitu asimetriju udesno. Razlika izmedju srednje vrednosti (€96.89) i medijane (€67.80) iznosi skoro €29 — vecina klijenata placa relativno niske premije (masa distribucije oko €67), ali postoji znacajan broj visokorizicnih profila kojima se naplacuju ekstremno visoke premije, sto vuci srednju vrednost gore.

Standardna devijacija od €115.55 je veca od same srednje vrednosti — distribucija je izuzetno siroka. Maksimalna cena od **€4,370.41** je daleko najvisa na trzistu i direktno govori da Insurer_A ne odbija visokorizicne klijente vec ih prihvata uz odgovarajucu cenu. Ovo je svesna strategija: prihvati sve, ali cenom kompenzuj rizik.

Za prosecnog klijenta medijana od €67.80 cini Insurer_A veoma atraktivnim. Ali klijent sa losim bonus-malus rejtingom ili skupim vozilom moze platiti i visestruko vise od minimalnog iznosa.

![Distribucija cena](../figures/insurer_a/01_price_distribution.png)

### Pozicija na trzistu

Insurer_A je ubedljivo najjeftiniji osiguravac, sa prosecnom devijacijom od **-21.48%** i medijalnom od **-22.72%** ispod trzisnog proseka. Obe vrednosti su konzistentno negativne — drugi najjeftiniji (Insurer_F) je samo -12.34% ispod proseka.

Ova cenovna pozicija je rezultat penetracione strategije: niskom cenom privuci sto vise klijenata, a visokorizicne segmente monetizovati kroz visoke premije i fransize. Marginalna dobit po polici je niza, ali obim polica je daleko najveci.

Mala razlika izmedju prosecnog i medijalnog odstupanja znaci da je jeftinost konzistentna kroz celu distribuciju — nije samo efekat nekoliko jeftinih ponuda, vec sistematska cenovna strategija.

![Pozicija na trzistu](../figures/insurer_a/08_market_deviation.png)

---

## 2. Profil kupaca koje cilja

### Tip pokrivenosti

| Tip | Insurer_A | Trzisni prosek |
|---|---|---|
| Limited casco | 43.9% | 44.0% |
| Casco | 29.7% | 30.3% |
| MTPL | 26.4% | 25.7% |

Distribucija je gotovo identicna trzisnom proseku — Insurer_A ne specijalizuje se za odredjeni tip pokrivenosti vec nudi siroki spektar. Blago povecano ucesceTPL (26.4% vs 25.7%) moze ukazivati da privlaci i klijente koji traze samo obavezno osiguranje, tj. najosetljivije na cenu korisnike.

![Tip pokrivenosti](../figures/insurer_a/02_coverage_type.png)

### Starosni profil

| Starost | Insurer_A | Trzisni prosek |
|---|---|---|
| 18-25 | **35.5%** | ~32% |
| 26-35 | 24.8% | ~27% |
| 36-45 | 15.5% | ~16% |
| 46-55 | 11.5% | — |
| 56-65 | 7.8% | — |
| 65+ | 4.9% | — |

Visoko ucesce grupe 18-25 (35.5% vs ~32% prosek) direktno govori da Insurer_A aktivno privlaci mlade vozace — statisticki najrizicniju kategoriju. Ovo je konzistentno sa agresivnom cenovnom strategijom: niske cene privlace mlade vozace koji su osetljivi na cenu, a povecani rizik se pokriva visokim franSizama i premijama za specificne profile.

Relativno nize ucesce grupe 26-35 (24.8% vs 27%) moze biti posledica toga sto ta starosna grupa ima vise iskustva i bolje istrazuje alternative.

![Starosni profil kupaca](../figures/insurer_a/03_age_profile.png)

---

## 3. Faktori koji uticu na cenu

### Bezstetetne godine (Claim-Free Years)

Insurer_A primenjuje popust od **-2.372 EUR po godini bez stete** — jedan od najmanjih na trzistu. Trzisni prosek je ~-3 EUR/godini, a vise konkurenata nudi popust od -3.5 EUR/godini pa i vise.

Slaba osetljivost na bezstetetne godine ima dve implikacije:
1. Insurer_A relativno malo nagradjuje klijente sa dobrom vozackom istorijom.
2. Razlika u ceni izmedju iskusnog vozaca bez steta i pocetnika je relativno manja nego kod konkurencije.

Ova strategija je logicna u kombinaciji sa niskim baznim cenama — Insurer_A privlaci klijente cenom, a ne sistemom nagradjivanja lojalnosti.

![Bezstetetne godine vs cena](../figures/insurer_a/04_claim_free_vs_price.png)

### Vrednost vozila

Insurer_A naplacuje **+0.926 EUR na svakih 1,000 EUR vrednosti vozila** — drugi po velicini efekat na trzistu (posle Insurer_C sa +0.972). Ovaj relativno jak efekat znaci da ce vlasnici skupih vozila platiti znatno vise.

Na primer, razlika izmedju vozila od €10,000 i €50,000 prevodi se u povecanje premije od ~€37 godisnje samo po ovom faktoru. Za kasko pokrivenost, ovo je ocekivano i opravdano — skuplja vozila generisu skuplje stete.

Visoka osetljivost na vrednost vozila sugeriSe da Insurer_A svesno kreira jeftine ponude za vozila srednje vrednosti, dok premijum vozila nose odgovarajuce vise premije.

![Vrednost vozila vs cena](../figures/insurer_a/05_vehicle_value_vs_price.png)

### Starost vozila

Starija vozila generalno nose nize kasko premije (manja vrednost = manji potencijalni gubitak) ali potencijalno vise MTPL premije. Grafikon pokazuje ovu inverznu vezu za kasko segment.

![Starost vozila vs cena](../figures/insurer_a/06_vehicle_age_vs_price.png)

### Kriminalitet i lokacija

Pozitivna korelacija izmedju stope kriminaliteta i cene osiguranja, posebno za kasko (veca verovatnoca kradje). Insurer_A, koji prihvata siroki spektar rizika, ne primenjuje ekstremne penale za kriminalitet ali efekat je vidljiv.

![Kriminalitet vs cena](../figures/insurer_a/09_crime_vs_price.png)

### Urbana kategorija

Urbane sredine nose visu cenu zbog gustine saobracaja, veceg broja nezgoda i kriminaliteta. Pozitivna veza izmedju stepena urbanizacije i premije.

![Urbana kategorija](../figures/insurer_a/10_urban_category.png)

### Tip goriva

Elektricna i hibridna vozila imaju specificne cenovne karakteristike — vece vrednosti vozila ali i manji rizik odredjenih steta. Insurer_A kao sveobuhvatni igrac verovatno nema drasticnih razlika po gorivu.

![Tip goriva](../figures/insurer_a/11_fuel_type.png)

---

## 4. Fransiza

Insurer_A ima srednju fransizu od **€116.28** i medijanu od **€150.00**. Medijana veca od srednje vrednosti ukazuje da vecina klijenata ima fransizu od tacno €150, ali postoji manji broj klijenata sa znatno nizom ili nultom franSizom.

Visoka fransiza je kljucni mehanizam riziko-upravljanja: prihvataju se visokorizicni klijenti (posebno mladi vozaci 18-25), ali se deo finansijskog rizika prebacuje na klijenta. Klijent placa nizu premiju, ali manje stete snosi sam. Ovo smanjuje broj sitnih odSteta koje su administrativno skuplje za obradu.

Kombinacija **niske premije + visoke fransize** je svestan kompromis koji posebno privlaci mlade vozace osetljive na mesecni trosak.

![Fransiza](../figures/insurer_a/07_deductible.png)

---

## 5. Poredenje sa konkurencijom

Insurer_A dominira na vecini dimenzija:
- **Cena**: -21.5% ispod proseka — ubedljivo najjeftiniji
- **Pokrivenost**: 97.4% — ubedljivo najsira
- **Maks. cena**: €4,370.41 — prihvata najrizicnije profile
- **Std devijacija**: €115.55 — najsira distribucija
- **Fransiza**: €150 medijana — kompenzuje niske premije

Jedino gde Insurer_A nije lider je CFY osetljivost (-2.37 vs prosek -3) — iskusni vozaci sa dugom istorijom bez steta dobijaju bolje uslove kod Insurer_B ili Insurer_E.

![Poredenje sa konkurentima](../figures/insurer_a/12_vs_competitors.png)

---

## 6. Zakljucak — Strateska analiza

### Ko je ovaj osiguravac?

Insurer_A je dominantni volumenski igrac sa strategijom "prihvati sve, ali cenom upravljaj rizikom". Sa 97.4% pokrivenoscu trzista i niskom medijalnom cenom od €67.80, privlaci siroku bazu klijenata — od najjeftinijeg mladog vozaca do najrizicnijeg vozila. Visoke fransize (medijana €150) su mehanizam koji zadrzava niske premije dok kontrolise izlozenost malim stetama.

### Zasto biraju te korisnike?

Insurer_A svesno privlaci mlade vozace (35.5% u grupi 18-25) niskim cenama, znajuci da ce visoke fransize filtrirati sitne stete i da ce premije za rizicne profile biti dovoljno visoke. Geografski i po tipu vozila nema selekcije — prisutni su svuda.

### Zasto su cene takve?

Penetraciona cenovna strategija: niske cene za prosecne profile radi osiguravanja volumena, eksponencijalno vise cene za visokorizicne profile. Skala od 527,000+ polica omogucava rasporedivanje operativnih troskova i diverzifikaciju rizika.

### Kljucni faktori cena (rangirani)

1. **Tip pokrivenosti** — kasko vs limited casco vs MTPL
2. **Vrednost vozila** (+0.926 EUR/1,000 EUR) — jak efekat
3. **Starost vozaca** — mladi vozaci znacajno skuplje
4. **Bezstetetne godine** (-2.372 EUR/godini) — umeren efekat
5. **Lokacija/kriminalitet** — sekundarni faktor

### Snage i slabosti

| | |
|---|---|
| **Snage** | Najsira pokrivenost trzista (97.4%); Najnize cene za prosecne profile; Prihvata rizicne klijente koje drugi odbijaju; Jak brend pristupacnosti |
| **Slabosti** | Visoka fransiza (€150) moze odbiti klijente koji zele nultu fransizu; Slab bonus-malus sistem (-2.37 vs prosek -3); Visoka varijabilnost cena (std €115.55) stvara nepredvidivost |

---
*Analiza zasnovana na 527,372 ponuda iz block1_train skupa podataka.*
