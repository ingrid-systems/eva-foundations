---
name: huisstijl
description: >
  De huisstijl-skill van het EVA-systeem. Zorgt dat alles wat je visueel of
  opgemaakt laat maken (document, pagina, presentatie, social-graphic, e-mail,
  artifact) on-brand is. Leest je huisstijl uit HUISSTIJL.md in About Me/Huisstijl
  en haalt logo's, fonts en foto's uit Huisstijl/Assets. Heb je nog geen
  HUISSTIJL.md, dan richt hij hem samen met je in vanuit je brand bible, Canva
  Brand Kit, website en logobestanden. Werkt ook voor de huisstijl van een klant,
  vanuit de Huisstijl-map in die klantmap. TRIGGERS op @huisstijl, "huisstijl",
  "branding", "on-brand", "in mijn stijl", "in mijn huisstijl", "merkkleuren",
  "brand colors", "brand fonts", "logo", "richt mijn huisstijl in", "leg mijn
  huisstijl vast", "mijn logo is veranderd", of elke vraag om iets visueels of
  opgemaakts in de juiste merkstijl te maken.
---

# Huisstijl

Deze skill is voor iedereen hetzelfde. Wat bij jouw merk hoort, staat niet hier
maar in je eigen huisstijlmap. Pas deze skill dus niet aan: een update van de
plugin zou je aanpassingen overschrijven. Wil je iets anders, pas dan
HUISSTIJL.md aan.

## De huisstijlmap

De huisstijlmap is de map waar HUISSTIJL.md en de merkbestanden staan:

- **Je eigen merk:** `About Me/Huisstijl` in je AI Library.
- **Een klant:** de map `Huisstijl` in de klantmap van die klant.

Werk je in een klantproject, gebruik dan de huisstijlmap van die klant, nooit je
eigen. Is niet duidelijk voor welk merk iets is, vraag het.

Vaste indeling bij het inrichten:

```
Huisstijl/
  HUISSTIJL.md         de huisstijl die je leest
  [brand bible of merkdocument, als die er is]
  Assets/
    Logo's/            schone PNG's, plus het origineel als PDF of SVG
    Fonts/             .ttf of .otf, alleen bij eigen of betaalde fonts
    Achtergronden/     vaste achtergronden of beeldelementen
    Foto's/            optioneel, alleen als er foto's zijn
```

Bij het toepassen ga je niet uit van deze indeling, maar van de paden die in
HUISSTIJL.md staan. Paden in HUISSTIJL.md zijn relatief aan de huisstijlmap
(bijvoorbeeld `Assets/Logo's/logo-dark.png`). Zo werkt de skill ook bij een
afwijkende indeling.

**Bestanden vinden.** Met een gekoppelde AI Library lees je de huisstijlmap
direct. Zonder gekoppelde map (onderweg) zoek je via Google Drive: eerst de map
About Me, dan Huisstijl, dan de submap. Zoek nooit alleen op bestandsnaam, want er
kunnen meer bestanden met dezelfde naam bestaan. Kun je een bestand niet
bereiken, zeg dat. Maak nooit zelf een logo na en kopieer merkbestanden nooit naar
een werkmap.

## Welke stand

- **Toepassen:** er moet iets visueels of opgemaakts gemaakt worden en
  HUISSTIJL.md bestaat. Dit is de gewone stand.
- **Inrichten:** HUISSTIJL.md bestaat nog niet, of de gebruiker vraagt om de
  huisstijl vast te leggen.
- **Bijwerken:** HUISSTIJL.md bestaat en er verandert iets (nieuw logo, andere
  kleur, extra foto's).

Ontbreekt HUISSTIJL.md terwijl er iets gemaakt moet worden: zeg dat de huisstijl
nog niet is vastgelegd en bied aan hem in te richten. Verzin in de tussentijd
nooit zelf kleuren, fonts of waarden.

## Stand toepassen

1. Lees HUISSTIJL.md van de juiste huisstijlmap voordat je iets visueels of
   opgemaakts maakt. Dat geldt voor documenten, pagina's, presentaties,
   social-graphics, e-mails, artifacts en elk ander zichtbaar resultaat.
2. **De huisstijl bepaalt het wat én het hoe.** Kleuren, fonts en logo zeggen wélke
   middelen je gebruikt. De brand-principes (sectie 5) bepalen hoe je ze
   samenstelt, want dezelfde kleuren en fonts kunnen on-brand of off-brand voelen
   afhankelijk van compositie, ruimte en accentgebruik.
3. **Output-skills bouwen hierop voort.** Staat er in sectie 7 een skill voor het
   medium (Word, slides, HTML), gebruik die voor de techniek. Die neemt kleuren,
   fonts en principes van HUISSTIJL.md over en wijkt alleen af waar het medium dat
   echt afdwingt (bijvoorbeeld wit papier bij printen). Wijk je af, benoem dat.
   Staat er geen skill, pas HUISSTIJL.md dan rechtstreeks toe en meld dat er nog
   geen mediumspecifieke skill is.
4. **Bij twijfel wint HUISSTIJL.md**, tenzij de gebruiker iets anders zegt.
5. **Logo's, fonts en achtergronden** haal je via de paden in HUISSTIJL.md.
6. **Foto's:** kies via de tabel in sectie 8 (wat staat erop, waarvoor). Open
   alleen de foto die je gaat gebruiken, niet de hele map.
7. Loop voor je oplevert de on-brand checklist in sectie 6 af.
8. Staan er nog `[vierkante haken]` of `[TODO]` in een deel dat je nodig hebt,
   gebruik ze niet als echte data. Meld welk deel ontbreekt.

## Stand bijwerken

Werk alleen in de huisstijlmap van het merk dat verandert, en voor je eigen merk
alleen in het project About Me Edits. Laat zien wat je wilt wijzigen in HUISSTIJL.md
en welke bestanden je toevoegt of vervangt, en wacht op akkoord. Een nieuw logo
maak je schoon zoals in stap 1 hieronder. Overschrijf nooit een bestaand bestand
zonder akkoord. Controleer na afloop dat elk pad in HUISSTIJL.md bestaat.

## Stand inrichten

**Waar.** Je eigen huisstijl richt je in vanuit het project About Me Edits, met de
AI Library gekoppeld. Ben je daar niet, zeg dat en stop. De huisstijl van een klant
richt je in vanuit het project van die klant, met de klantmap gekoppeld.

**Vooraf.** Check of de huisstijlmap bestaat en bereikbaar is. Ontbreken Assets of
de submappen Logo's, Fonts en Achtergronden, stel voor om ze aan te maken en doe
dat na akkoord. Foto's maak je alleen aan als er foto's zijn.

**Wat de gebruiker aanlevert.** Vertel aan het begin wat er nodig is. Niet elk merk
heeft alles; lever aan wat er is. Hoe hoger in de lijst, hoe betrouwbaarder:

- **Brand bible of merkdocument** van een designer (PDF, document of afbeeldingen).
  Dit bestand bewaar je los in de huisstijlmap, naast HUISSTIJL.md.
- **Canva Brand Kit** als screenshots: één van het kleurenoverzicht (met hex-codes),
  en per font één met de weergave opengeklapt, zodat naam, rol en grootte
  zichtbaar zijn.
- **Website-URL** plus screenshots van het Branding-tabblad in de
  Firecrawl-playground (gratis, zonder account).
- **Logobestanden** (hoofdlogo, lichte of witte versie, beeldmerk), het liefst als
  PDF.
- **Fontbestanden** bij eigen of betaalde fonts, als .ttf of .otf.
- **Vaste achtergronden of beeldelementen**, als het merk die heeft.
- **Foto's** die je in je uitingen gebruikt (optioneel). Een handvol
  uitgekozen foto's, niet je hele fotobibliotheek. Bij voorkeur JPG of PNG.
- **Twee of drie voorbeelddesigns** (een carrousel, een document, een slide), voor
  de visuele feel.

Screenshots van Canva en Firecrawl zijn eenmalige invoer; die hoeven niet bewaard
te worden.

Vul HUISSTIJL.md op basis van `references/HUISSTIJL-template.md`. Volg daarbij de
werkwijze hieronder.

**Rol en doel.** Je vult HUISSTIJL.md voor dit merk, volgens `references/HUISSTIJL-template.md`: acht secties (merkkleuren, kleurgebruik, typografie, logo, brand-principes, checklist, output-skills, foto's). Dit is een **puur visuele** huisstijl. Leg geen tone of voice, kernboodschappen of teksten vast, ook niet als een bron die aanlevert; negeer dat deel. Werk source-first, verzin niets, en zet `[TODO]` waar je iets niet weet. Werk sectie voor sectie: vul af, toon het resultaat, en vraag bevestiging voordat je doorgaat.

**Bronhiërarchie (bij tegenspraak wint de hogere bron):**
1. Brand bible of aangeleverd merkdocument van een designer.
2. Canva Brand Kit (kleuren en fonts).
3. Firecrawl-scan van de website.

Is een hogere bron afwezig, dan schuift de eerstvolgende bron door naar boven. Is alleen de Firecrawl-scan aanwezig, dan is die leidend. Een waarde die alleen uit de scan komt en niet in een hogere bron staat, neem je nooit stilzwijgend over: je meldt hem en vraagt wat ermee moet.

**De bronhiërarchie verschilt per onderdeel:**
- **Kleuren:** neem de hex-codes uit de hoogst beschikbare bron. Een Firecrawl-scan is alleen dubbelcheck.
- **Fontnamen:** lees ze af uit de bron waar ze letterlijk staan. Verzin een fontnaam nooit op basis van hoe een font eruitziet.
- **Fontrollen** (titel, kop, body): leid af uit de brand bible, de aangeleverde fontweergaven en de voorbeelddesigns, niet uit een Firecrawl-scan.
- **Logo's:** de aangeleverde bestanden zijn leidend.

**Geen bron, geen huisstijl.** Is er geen enkele bruikbare merkbron aangeleverd, vul dan niets in. Meld dat dit traject een bestaande huisstijl vastlegt en geen kleuren of fonts verzint, en vraag de gebruiker eerst een bron aan te leveren.

**Stap 0 - Bronnen inventariseren.** Stel vast wat er is aangeleverd: brand bible of merkdocument, Canva-screenshots van kleuren en fonts, een Firecrawl-scan van de website, logobestanden (bij voorkeur PDF), eventuele fontbestanden, en voorbeelddesigns. Ontbreekt iets, ga door met wat er is en markeer de gaten. Is er niets bruikbaars, stop volgens "geen bron, geen huisstijl".

**Stap 1 - Logo's klaarzetten (doe dit eerst, voordat je iets visueels beoordeelt).** Vraag de logo's bij voorkeur als **PDF** op: transparante PNG's renderen vaak verkeerd (zwart in Word, of op zwart samengesteld), een PDF geeft het schoonste resultaat. Handel per bestandstype af:

- **PDF:** zet het om naar een transparante PNG op hoge resolutie, bijvoorbeeld met `pdftocairo -png -transp -r 300 logo.pdf logo`. Het resultaat is je master; sla het op als `_master.png`.
- **PNG:** PNG's dragen vaak een CMYK-profiel (rendert zwart in Word) of worden bij inlezen op zwart samengesteld. Draai de opschoon-code hieronder in de sandbox. Installeer Pillow als het mist (`pip install pillow --break-system-packages`).

```python
from PIL import Image
import os

def normaliseer(pad, output_dir):
    naam = os.path.splitext(os.path.basename(pad))[0]
    img = Image.open(pad).convert("RGBA")          # forceer RGBA, strip raar/CMYK-profiel
    # preview: plat op wit, altijd zichtbaar, voor beoordelen
    wit = Image.new("RGBA", img.size, (255, 255, 255, 255))
    Image.alpha_composite(wit, img).convert("RGB").save(
        os.path.join(output_dir, f"{naam}_preview.png"))
    # master: schone RGBA zonder ICC, transparantie behouden, voor plaatsing
    img.save(os.path.join(output_dir, f"{naam}_master.png"))
```

Sla de `_master.png`-versies op in `Assets/Logo's` met heldere namen (logo-dark.png, logo-white.png, submark.png). Zet het originele PDF- of SVG-bestand ernaast met dezelfde naam (logo-dark.pdf), voor drukwerk. De `_preview.png` is alleen om te beoordelen en bewaar je niet. Overschrijf geen bestaand bestand zonder akkoord. Toon de `_preview.png` ter bevestiging. Ontbreekt een variant die het merk nodig heeft (bijvoorbeeld een witte versie voor donkere achtergronden), meld dat en vraag de gebruiker die aan te leveren. Verzin geen varianten.

Zijn er vaste achtergronden of beeldelementen aangeleverd, zet ze ongewijzigd in `Assets/Achtergronden`.

**Stap 2 - Merkkleuren en kleurgebruik (secties 1 en 2).** Neem het kleurpalet uit de hoogst beschikbare bron: lees elke hex en geef hem een rol (hoofdkleur, bodytekst, achtergrond, accent, randen, gedempt). Is er een Firecrawl-screenshot, leg die ernaast als dubbelcheck en meld de verschillen:
- in beide bronnen: vastleggen;
- alleen in de hogere bron: vastleggen;
- alleen in de Firecrawl-scan: melden en vragen of de kleur een rol krijgt of wordt genegeerd. Een kleur die alleen uit een scan komt, kan web-only zijn (link, knop) en hoort dan niet in het palet.

Vul de kleurtabel én de kopieerlijst. Leid het kleurgebruik (sectie 2) af: lichte of donkere standaardlook, één dominante kleur plus spaarzaam accent. Toon en bevestig.

**Stap 3 - Typografie (sectie 3).** Haal de fontnamen uit de hoogst beschikbare bron. Volgorde: brand bible, dan Canva, dan de Firecrawl-scan. Gebruik Firecrawl alleen voor de naam als er niets hogers is, en nooit voor de rol. Bepaal per font het type en handel zo af:
- **Google Font:** de naam volstaat, de `.ttf` is vrij beschikbaar. Niets te uploaden.
- **Eigen of betaald font:** vereist een aangeleverd bestand. Accepteer alleen `.ttf` of `.otf`. Krijg je `.woff`/`.woff2`, vraag om de `.ttf`/`.otf` of converteer. Sla de aangeleverde fontbestanden op in `Assets/Fonts`.
- **Geen bestand beschikbaar:** leg de fontnaam plus de dichtstbijzijnde web-veilige vervanger vast en meld expliciet dat het een vervanger is, geen exacte match.

Stel voor elk merkfont een web-veilige fallback voor. Vul de hiërarchietabel met de rollen en richtgroottes uit de bron. Toon en bevestig.

**Stap 4 - Logo (sectie 4).** Vul de variant-tabel met de genormaliseerde logo's uit stap 1 en hun paden, relatief aan de huisstijlmap. Vul de regel Achtergronden met wat er in `Assets/Achtergronden` staat, of "geen". Stel standaardregels voor clear space, minimumformaat en verboden gebruik voor. Toon en bevestig.

**Stap 5 - Brand-principes (sectie 5), de visuele feel.** Leid de feel af uit de voorbeelddesigns, de brand bible en de logo-previews, niet uit de Firecrawl-scan. Kies per regel uit het keuzemenu en licht kort toe: achtergrond (warm/neutraal/donker), hoeken (scherp/licht afgerond/sterk afgerond), dichtheid (royaal/gebalanceerd/compact), accenten (subtiel/gebalanceerd/uitgesproken), randen (lijnen/vlakken/schaduwen/geen), beeldstijl. Stel 3 tot 5 ankerwoorden voor die de visuele indruk beschrijven (niet de tone of voice). Vraag expliciet "hoe ziet het er juist níet uit?" en gebruik dat antwoord voor de off-brand kolom. Toon en bevestig.

**Stap 6 - Output-skills (sectie 7).** Vraag welke output-skills al bestaan per medium (Word, website-HTML, leeromgeving-HTML, slides, social, e-mail). Vul in wat er is, zet `[TODO]` voor de rest.

**Stap 6b - Foto's (sectie 8, optioneel).** Zijn er foto's aangeleverd of staan ze al in `Assets/Foto's`, bekijk ze dan één voor één. Stel per foto een naam voor volgens onderwerp-situatie-stand, kleine letters met koppeltekens, bijvoorbeeld `ingrid-portret-staand.jpg`, `ingrid-laptop-liggend.jpg`, `werkplek-sfeer-liggend.jpg`. De stand (staand, liggend, vierkant) hoort erbij, want die bepaalt waar een foto past. Hernoem pas na akkoord. Vul daarna de tabel in sectie 8: bestand, wat er te zien is, waarvoor je hem gebruikt. Staan er herkenbare andere mensen op, vraag dan of de gebruiker toestemming heeft om de foto in uitingen te gebruiken. Zijn er geen foto's, zet in sectie 8 "geen" en maak de map niet aan. HEIC-bestanden van een iPhone kun je niet altijd openen; vraag dan om JPG of PNG.

**Stap 7 - Oplevering.** Loop de on-brand checklist (sectie 6) na. Controleer dat er geen `[vierkante haken]` of `[TODO]` meer staan die eigenlijk al bekend zijn. Check of geen enkele keuze vloekt met de off-brand kolom, en dat er geen tone of voice of kernboodschappen zijn binnengeslopen. Toon HUISSTIJL.md in zijn geheel en schrijf hem na akkoord in de root van de huisstijlmap. Controleer daarna dat elk pad in HUISSTIJL.md echt bestaat. Meld welke gaten als `[TODO]` zijn blijven staan en wat de gebruiker nog moet aanleveren.
