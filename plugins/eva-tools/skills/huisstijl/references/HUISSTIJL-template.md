# Huisstijl - [MERKNAAM]

> Dit is het sjabloon voor HUISSTIJL.md. De huisstijl-skill vult het in en zet het in
> de huisstijlmap (About Me/Huisstijl, of Huisstijl in een klantmap). Laat geen veld
> leeg: zet [TODO] neer als iets nog niet bekend is. Paden zijn relatief aan de
> huisstijlmap.

*Laatst bijgewerkt: [datum]*

---

## 1. Merkkleuren

Voer het merkpalet in. Geef elke kleur één heldere rol, zodat de AI weet waar de
kleur voor bedoeld is. Houd het palet compact: 4 tot 8 kleuren werkt het beste.

<!-- Vul per kleur: naam, hex, en de rol/het gebruik. RGB is optioneel. -->

| Naam        | Hex       | Rol / gebruik                                  |
|-------------|-----------|------------------------------------------------|
| [Naam]      | [#XXXXXX] | [bijv. hoofdkleur, koppen en primaire accenten] |
| [Naam]      | [#XXXXXX] | [bijv. secundair accent, lijnen, highlights]    |
| [Naam]      | [#XXXXXX] | [bijv. bodytekst]                               |
| [Naam]      | [#XXXXXX] | [bijv. lichte achtergrond / canvas]             |
| [Naam]      | [#XXXXXX] | [bijv. subtiele achtergrond, kaarten]           |
| [Naam]      | [#XXXXXX] | [bijv. randen, scheidingslijnen]                |
| [Naam]      | [#XXXXXX] | [bijv. gedempte tekst, bijschriften]            |
| [Naam]      | [#XXXXXX] | [bijv. tekst op donkere achtergrond]            |

**Snelle kopieerlijst:**

```
[Naam]:  #XXXXXX   ([rol])
[Naam]:  #XXXXXX   ([rol])
[Naam]:  #XXXXXX   ([rol])
```

---

## 2. Kleurgebruik

Leg vast hoe de kleuren zich tot elkaar verhouden. Dit voorkomt dat de juiste
kleuren tóch verkeerd worden gecombineerd.

- **Primaire combinatie:** [welke achtergrond + tekstkleur + accent vormen de
  standaard, bijv. lichte achtergrond met donkere tekst en één accentkleur]
- **Tekst op licht:** [welke tekstkleur, welke koppen]
- **Tekst op donker:** [welke tekstkleur, welke koppen]
- **Verhouding:** [welke kleur domineert, welke is dragend, welke is spaarzaam
  accent. Bijv. 1 hoofdkleur dominant, 1 accent spaarzaam]
- **Do:** [bijv. accentkleur rustig inzetten, voldoende contrast houden]
- **Don't:** [bijv. nooit twee accentkleuren naast elkaar, geen kleur op kleur met
  laag contrast]

---

## 3. Typografie

Leg de fonts en hun toepassing vast. Noem altijd een web-veilige fallback, zodat
output ook klopt waar het merkfont niet beschikbaar is.

- **Koppen-font:** [naam] - fallback: [bijv. een Google Font of systeem-serif/sans]
- **Body-font:** [naam] - fallback: [bijv. een Google Font of systeem-sans]
- **Eventueel accent-/citaatfont:** [naam of "geen"]
- **Fontbestanden:** [pad per font, bijv. Assets/Fonts/Merkfont-Regular.ttf, of "Google Font, geen bestand nodig"]

**Hiërarchie (richtlijn, niet absoluut):**

| Niveau            | Font        | Stijl                  | Indicatie grootte   |
|-------------------|-------------|------------------------|---------------------|
| Titel / H1        | [koppen]    | [bijv. bold]           | [bijv. 28-40pt/px]  |
| Sectiekop / H2    | [koppen]    | [bijv. bold]           | [bijv. 20-28pt/px]  |
| Subkop / label    | [body/koppen] | [bijv. caps, spacing] | [bijv. 10-14pt/px]  |
| Bodytekst         | [body]      | [regular]              | [bijv. 11-12pt/16px]|
| Bijschrift / fijn | [body]      | [regular]              | [bijv. 9-10pt]      |

**Typografie-regels:** [bijv. labels in hoofdletters met lichte letter-spacing;
koppen niet in hoofdletters; regelhoogte ruim voor leesbaarheid; of "geen
bijzondere regels"]

---

## 4. Logo

Leg de logovarianten en de gebruiksregels vast. Paden zijn relatief aan de
huisstijlmap.

| Variant     | Gebruik                                  | Pad                                         |
|-------------|------------------------------------------|---------------------------------------------|
| [Hoofdlogo] | [bijv. lichte achtergronden, covers]     | [Assets/Logo's/logo-dark.png (+ .pdf)]      |
| [Licht/wit] | [bijv. donkere achtergronden]            | [Assets/Logo's/logo-white.png (+ .pdf)]     |
| [Submark]   | [bijv. profielfoto, favicon, watermerk]  | [Assets/Logo's/submark.png (+ .pdf)]        |

- **Achtergronden:** [wat er in Assets/Achtergronden staat en waarvoor, of "geen"]

- **Achtergrondkeuze:** [welke variant op welke achtergrond, zodat er altijd
  voldoende contrast is]
- **Vrije ruimte (clear space):** [bijv. minimaal de hoogte van een hoofdletter van
  het woordmerk rondom]
- **Minimum formaat:** [bijv. 120px breed digitaal / 25mm print voor het hoofdlogo]
- **Verboden:** [bijv. niet vervormen, niet herkleuren buiten de goedgekeurde
  varianten, niet op een rommelige of te lichte/donkere achtergrond plaatsen]

---

## 5. Brand-principes (de geoperationaliseerde feel)

Dit is wat een ontwerp echt on-brand laat voelen, los van kleur en font. Geen
sfeerproza, maar concrete keuzes die een AI direct kan toepassen. Kies per regel een
optie en licht hem kort toe.

- **Achtergrond:** warm / neutraal / donker - [keuze + toelichting, bijv. "warm:
  gebroken wit boven puur wit"]
- **Hoeken:** scherp / licht afgerond / sterk afgerond - [keuze]
- **Dichtheid en witruimte:** royaal en luchtig / gebalanceerd / compact - [keuze]
- **Accenten:** subtiel / gebalanceerd / uitgesproken - [keuze]
- **Randen en scheiding:** dunne lijnen / vlakken en kleurblokken / schaduwen /
  geen - [keuze]
- **Beeld en fotografie (optioneel):** [bijv. echte mensen, natuurlijk licht /
  productshots / illustraties / abstracte vormen / "niet van toepassing"]
- **Ankerwoorden (3 tot 5):** [woord], [woord], [woord], [woord], [woord]

**On-brand vs off-brand (kort):**

| Aspect       | On-brand                     | Off-brand                      |
|--------------|------------------------------|--------------------------------|
| Achtergrond  | [keuze uit hierboven]        | [het tegenovergestelde]        |
| Accenten     | [keuze]                      | [bijv. felle of neon kleuren]  |
| Sfeer        | [ankerwoorden]               | [wat het merk juist niet is]   |
| Ruimte       | [keuze]                      | [bijv. vol, druk, opeengepakt] |

---

## 6. On-brand checklist

Loop deze lijst af voordat je een visuele of opgemaakte output oplevert:

- [ ] Alleen kleuren uit het palet (sectie 1) gebruikt, elk in de juiste rol
- [ ] Kleurcombinaties volgen sectie 2 (juiste tekst op licht/donker, juiste
      verhoudingen)
- [ ] Koppen in het koppen-font, bodytekst in het body-font, met correcte fallback
- [ ] Typografische hiërarchie en regels uit sectie 3 toegepast
- [ ] Logo: juiste variant uit de paden in sectie 4, passend bij de achtergrond,
      voldoende vrije ruimte, niet vervormd, geherkleurd of nagemaakt
- [ ] Brand-principes uit sectie 5 toegepast (achtergrond, hoeken, dichtheid,
      accenten)
- [ ] Geen kleuren, fonts of effecten gebruikt die buiten deze huisstijl vallen
- [ ] Eindindruk past bij de ankerwoorden, niet bij de off-brand kolom

---

## 7. Output-specifieke skills

Deze laag levert het merk-DNA. De uitvoering per medium zit in aparte skills. Vul in
welke skill voor welk medium geldt, zodat de AI weet waar hij de techniek vindt.

| Medium                  | Skill              |
|-------------------------|--------------------|
| Word / documenten       | [skillnaam of TODO]|
| Website-HTML            | [skillnaam of TODO]|
| HTML voor leeromgeving  | [skillnaam of TODO]|
| Presentaties / slides   | [skillnaam of TODO]|
| Social-graphics         | [skillnaam of TODO]|
| E-mail                  | [skillnaam of TODO]|

Staat er nog geen aparte skill voor een medium, dan past de AI deze huisstijl
zo goed mogelijk rechtstreeks toe en meldt dat er nog geen mediumspecifieke skill is.

---

## 8. Foto's

Foto's die in uitingen gebruikt mogen worden. Namen volgens onderwerp-situatie-stand.
Laat deze sectie op "geen" staan als er geen foto's zijn.

| Bestand                               | Wat staat erop                  | Waarvoor                         |
|---------------------------------------|---------------------------------|----------------------------------|
| [Assets/Foto's/naam-portret-staand.jpg] | [bijv. portret, lachend, buiten] | [bijv. over mij, profiel, slides] |
