---
name: systeem-review
description: De maandelijkse review van je AI Library, uitgevoerd door je HR Manager. Haalt de nieuwste standaardbestanden op en vergelijkt de versie, meet de map met een script, toetst aan HR-Manager-standaardregels.md en de afwijkingen in je README's, stelt nieuwe submappen voor waar bestanden nog geen vaste plek hebben, maakt Output leeg, schrijft een reviewrapport en ruimt daarna blok voor blok op na jouw akkoord. TRIGGERS op @review, "systeem-review", "maandelijkse review", "review mijn systeem", "review mijn AI Library", "ruim mijn AI Library op", "opschoonronde", "klopt mijn mappenstructuur nog", "check mijn structuur", "Output opruimen", "wat kan naar archief", "staan mijn README's nog goed", "zijn mijn standaardregels nog actueel", of elke vraag om de AI Library te controleren, op te ruimen of te archiveren. Ook wanneer iemand zegt dat het een zooitje wordt of dat Claude dingen niet meer terugvindt.
---

# Systeem-review

Een AI Library slijt. Bestanden blijven in Output staan als het werk al lang af is, de app maakt zelf mappen aan die niet in je structuur horen, een MEMORY.md groeit tot niemand hem meer leest, en dingen die je vaker maakt hebben nog geen eigen plek. Deze review zet dat elke maand recht: meten, toetsen, rapporteren, en pas daarna opruimen, met jou aan het stuur.

## Waar deze skill draait

In het project van je HR Manager, met de complete AI Library gekoppeld. Het rapport en het onderhoud horen bij hem. Zie je geen AI Library met About Me, Aanbod, Projecten, Operations en Inspiration, zeg dat dan en stop: zonder de hele map is een review niet betrouwbaar.

Draait de review als geplande taak, dan is er niemand om akkoord te geven. Doe dan stap 1 tot en met 4: versiecheck als melding, meten, toetsen, rapport. Voer niets uit uit de blokken. Sluit af met een bericht: de review staat klaar, open het rapport in je HR Manager en zeg "@review verder" om op te ruimen.

## Vaste principes

- Meten gaat voor oordelen. Het script telt, jij weegt. Noem geen mappen of bestanden die je niet hebt gezien.
- Een opgeschreven afwijking is een afspraak. Staat in de README van een map waarom iets anders is ingericht, dan meld je het niet als fout. Zo stelt niet elke review dezelfde bewuste keuze opnieuw ter discussie.
- Je delegatiegrenzen gelden. Verplaatsen en hernoemen: eerst laten zien wat, en wachten. Verwijderen: per item. Een bestand van iemand anders wijzigen: alleen op uitdrukkelijke opdracht. Resources is bronmateriaal van de eigenaar: daar verander je niets zonder dat hij erom vraagt.
- Elke actie die bestanden toevoegt, verplaatst of hernoemt, eindigt met een bijgewerkte README van de betrokken map. Wijst een MEMORY.md of een skill naar het oude pad, dan werk je dat pad ook bij.
- Vangnet: wat de review niet direct weggooit, gaat naar een map `_backup review JJJJ-MM-DD` in de werkmap, met de datum van vandaag. Ook de oude versie van een MEMORY of README die je inkort of uitsplitst, gaat daarheen. Elke review begint met de backupmappen die ouder zijn dan 28 dagen: leg ze in één lijst voor en verwijder ze na akkoord. Lukt verwijderen niet, dan leegt de eigenaar ze zelf.
- Nederlands, kort en feitelijk, zonder em-dashes. Noem altijd de concrete map- of bestandsnaam.
- Elke chat van de review eindigt met wat nog open blijft, in een korte lijst, en de zin: "Start een nieuwe chat bij je HR Manager en typ @review verder." Ook als je alleen hebt gemeten.

## Stap 0: voorbereiden

1. Lees `Operations/Administratie/Resources/HR-Manager-standaardregels.md` en `Rolprofielen.md`. Dat is de toetssteen. Ontbreken ze, meld dat en gebruik voor deze review de versie van GitHub (stap 1).
2. Lees README.md en MEMORY.md van `Operations/Administratie/Output/Systeem/`, de werkmap van de HR Manager. Daar staan eerdere besluiten over de inrichting. Wat daar of als afwijking in een README al besloten is, vraag je niet opnieuw.
3. Zoek daar het vorige rapport (`Systeem-review-*.md`, nieuwste datum). Is het jonger dan 28 dagen en staat er op de afvinklijst nog iets open, dan start je geen nieuwe review: je gaat verder met de eerste werkmap die niet is afgevinkt. Is het ouder, dan begin je met wat er toen open bleef.

## Stap 1: versiecheck van de standaardbestanden

Haal de nieuwste versie op:

- https://raw.githubusercontent.com/ingrid-systems/eva-foundations/main/standaardbestanden/HR-Manager-standaardregels.md
- https://raw.githubusercontent.com/ingrid-systems/eva-foundations/main/standaardbestanden/Rolprofielen.md

Vergelijk de regel `Versie JJJJ-MM-DD` bovenaan met die in jouw kopie in `Operations/Administratie/Resources/`. Geen versieregel in de lokale kopie betekent: ouder dan elke versie op GitHub.

- Zelfde versie: één regel in het rapport.
- Nieuwere versie op GitHub: zet in het rapport per sectie in gewone taal wat er verandert. Staat er in jouw kopie tekst die in geen van beide versies voorkomt (een eigen aanvulling), noem die apart. Vervangen hoort in blok D: pas na een uitdrukkelijk ja, en een eigen aanvulling neem je alleen over als de eigenaar dat zegt.
- Ophalen lukt niet: meld het in één regel en ga door.

Toets deze review aan de nieuwste versie die je hebt gezien.

## Stap 2: meten

Het script `scripts/inventaris.py` staat naast deze SKILL.md. Kopieer het naar een tijdelijke plek buiten de AI Library en draai het op de machine waar de map staat:

```
python3 inventaris.py "/pad/naar/AI Library" --json /tmp/systeem-review.json
```

Opties: `--maand 30` (dagen waarna een bestand in Output of een voorstel of open punt in een MEMORY wordt voorgelegd), `--stil 60` (dagen waarna een project stil heet), `--memory-regels 40`, `--readme-kb 15`, `--patroon 3` (minimaal aantal bestanden voor een submapvoorstel), `--backup 28` (dagen waarna een backupmap weg mag).

Het script levert per werkmap: README, MEMORY, CLAUDE.md, Output, Resources, beheerder-regel, losse bestanden in de root, eigen submappen, regels in MEMORY, grootte van README, oude losse bestanden in Output en patronen in bestandsnamen. Daarnaast voor de hele map: mappen die niet in de structuur horen (zoals `Claude outputs`), dubbele bestanden, `_to_delete`-mappen, backupmappen met hun leeftijd, AGENTS.md, Operations/Team, About Me en Bronarchief.

Geen Python beschikbaar: doe het met mapoverzichten, houd dezelfde punten aan en zeg in het rapport dat het handmatig is gedaan.

## Stap 3: toetsen

Loop de uitkomst langs de standaardregels en langs de afwijkingen in de README's. Lees gericht de README van elke map waar het script iets vindt: vaak staat de verklaring er al. Wat verklaard is, valt af.

**Structuur** (standaardregels sectie 2 en 3)
- De root van de AI Library bevat alleen de hoofdmappen. Losse bestanden en onbekende mappen zijn een bevinding.
- `Claude outputs` maakt de app zelf aan; die map hoort nergens. Per bestand: staat dezelfde inhoud elders, dan gaat het naar de backupmap. Is het uniek, dan stel je de werkmap voor waar het thuishoort, op basis van naam en inhoud. Bij twijfel vraag je het.
- Een map die zelf een About Me bevat (een test of kopie van de hele structuur) verwart elke review: voorstel om te archiveren of weg te halen.
- Dubbele bestanden met `(1)`, `kopie`, `copy` of `-1` in de naam: is de inhoud gelijk aan het origineel, dan is het een kandidaat voor de backupmap. Is hij anders, dan vraag je welke blijft.

**Werkmappen** (sectie 3 en 4)
- Output, Resources, README.md en MEMORY.md waar de standaardregels ze vragen. Geen Output en Resources onder Aanbod, About Me en Bronarchief, tenzij de README het als afwijking noemt.
- De root van een werkmap bevat alleen README.md, MEMORY.md en CLAUDE.md. Een los bestand gaat naar Output (door Claude gemaakt) of Resources (door de eigenaar aangeleverd).
- Eigen submappen naast Output en Resources mogen als ze een vaste functie hebben en in de README staan. Voorbeelden: `Klanten/` in `Operations/Administratie`, `Modules/` en `Marketing/` in een programmamap onder Aanbod. Staat zo'n map niet in de README, dan is dat een bevinding voor blok A, geen fout in de map.
- Een werkmap met een aangenomen medewerker heeft de beheerder-regel en een CLAUDE.md. Een map zonder medewerker heeft nog geen beheerder-regel; dat is geen fout.
- Operations/Team heeft per medewerker een map met alleen AGENTS.md, zonder README, MEMORY, Output of Resources. Dat is zo bedoeld.

**Geheugen en navigatie** (sectie 8)
MEMORY.md bevat alleen wat een volgende sessie moet weten: bovenaan besluiten en lessen, daaronder onder een eigen kop voorstellen van Claude en wat nog openstaat. Wat af of achterhaald is, hoort eruit. Toets daaraan:
- Staat er iets in wat er niet hoort, zoals een verslag van wat er is gedaan, of een voorstel tussen de besluiten? Stel voor waar het heen moet of dat het eruit kan.
- Voorstellen en open punten van meer dan een maand oud: leg ze voor. Is het af, beslist of achterhaald, dan gaat de regel eruit.
- Een README die een werkdocument is geworden: voorstel om terug te gaan naar navigatie.
- Een regel die op twee plekken staat (Instructions for Claude, projectinstructie, CLAUDE.md) meld je alleen als de twee versies van elkaar verschillen. Staat dezelfde regel twee keer en zeggen ze hetzelfde, dan laat je hem staan.

**Output leegmaken**
Elk los bestand in de Output van een werkmap dat langer dan een maand niet is gewijzigd, komt op de lijst, in drie groepen:
1. Af en blijvend: naar de vaste plek. Dat is een submap in dezelfde werkmap (zoals `Je team aannemen`), een eigen map met een vaste functie (zoals `Klanten/`), of de programmamap onder Aanbod als het definitief lesmateriaal is. Twijfel je of iets definitief is, vraag het.
2. Tussenversie of hulpbestand: naar de backupmap in dezelfde werkmap.
3. Nog lopend: blijft staan.
Submappen in Output zijn al een vaste plek; die laat je met rust. Archiefprojecten sla je over.

**Nieuwe submappen voorstellen**
Kijk naar de patronen die het script geeft: groepen van drie of meer bestanden met hetzelfde naamdeel, of veel bestanden van dezelfde soort (beelden, decks, lespagina's), los in Output of in de root van een werkmap. Dat wijst op werk dat terugkomt en nog geen vaste plek heeft. Stel per patroon voor:
- Past het in een bestaande submap, dan verplaatsen naar die map.
- Anders een nieuwe submap, met een naam in de stijl van de submappen die er al staan en één zin over wat erin komt. Voorbeeld: achttien bestanden die met `Lovable-prompt-` beginnen in `Operations/Marketing/Output` worden `Output/Lovable-prompts/`.
- Een map met een vaste functie naast Output en Resources (zoals `Klanten/`) stel je alleen voor als het geen werk van Claude is, maar iets wat de eigenaar zelf bijhoudt.
Een patroon van een afgerond project is geen reden voor een nieuwe map: dat is Output leegmaken. Weeg zelf: een losse reeks van drie bestanden van één middag is geen patroon.

**Projecten**
Een project in `Projecten/Actueel` dat langer dan 60 dagen stil ligt, is een archiefkandidaat, geen archiefbesluit. Lees de README: wacht het op input, of is het klaar?

**Instructies**
- Staat er een AGENTS.md in de root, leg dan je geladen Instructions for Claude ernaast en laat de verschillen zien. Bijwerken gebeurt in blok A, na akkoord.
- De projectinstructies van de andere medewerkers staan niet op schijf. Die zie je niet; zet ze met (zelf doen) op de afvinklijst.

**About Me**
Alleen signaleren, nooit aanpassen: ontbreekt BRAND.md, is een Blueprint-map leeg. Bestaat `About Me/Review/`, noem dan hoeveel paren nog verwerkt moeten worden; een lege map betekent dat alles verwerkt is.

## Stap 4: rapport

Schrijf het rapport volgens `references/rapport-sjabloon.md` als `Systeem-review-JJJJ-MM-DD.md` in `Operations/Administratie/Output/Systeem/` en werk de README van die map bij. Geef daarna in de chat de stand in één oogopslag en de blokken in het kort. Begin niet ongevraagd met opruimen.

## Stap 5: opruimen, blok voor blok

Na het rapport stop je. Het rapport heeft een afvinklijst per werkmap, en die werk je bij zodra een werkmap klaar is. Elke ronde begint in een nieuwe chat en leest alleen de afvinklijst en het deel van het rapport dat hij nodig heeft. Begint een chat met @review verder, lees dan het nieuwste rapport en ga door met de eerste werkmap die niet is afgevinkt.

Voer alleen uit wat de eigenaar aanwijst, in deze volgorde:

**Blok A, aanmaken en bijwerken.** Na één akkoord op het blok: ontbrekende README.md, MEMORY.md, Output/ en Resources/ aanmaken waar de standaardregels ze vragen, README's bijwerken die achterlopen of een eigen submap niet noemen, AGENTS.md gelijktrekken met de Instructions for Claude. Per MEMORY, eerst laten zien en dan schrijven: wat er niet hoort of achterhaald is eruit, voorstellen en open punten onder hun eigen kop.

**Blok B, verplaatsen en nieuwe submappen.** Per groep, met de bestanden bij naam: Output leegmaken (groep 1 en 2), nieuwe submappen aanmaken en vullen, losse rootbestanden naar Output of Resources, `Claude outputs` leeghalen, projecten naar `Projecten/Archief`. Na elke verplaatsing de README van de bron- en doelmap bijwerken, en paden in MEMORY.md of skills die naar het bestand wezen.
Archiveren gaat zo: eerst de MEMORY.md van het project aanvullen met besluiten en lessen, dan in de README één regel "Gearchiveerd op [datum], reden: [...]", dan verplaatsen.

**Blok C, verwijderen.** Per item: noem het exacte pad, wacht op akkoord, verwijder alleen dat item. Kun je niet verwijderen, zet het in de backupmap en zet het met (zelf doen) op de afvinklijst.

**Blok D, beslissingen.** Vragen, geen acties: de nieuwe versie van de standaardbestanden overnemen, archiefkandidaten met twijfel, twee regels die elkaar tegenspreken, een map die er staat zonder dat iemand weet waarom. Eén voor één. Een besluit dat afwijkt van de standaard, schrijf je in de README van de map waar het geldt, zodat de volgende review het kent.

Wat de eigenaar zelf moet doen (een map legen die je niet kunt verwijderen, projectinstructies nalopen) zet je met (zelf doen) op de afvinklijst, bij de werkmap waar het hoort, met het exacte pad of de projectnaam. Zo'n regel vink je af zodra je in de map ziet dat het gedaan is. Alleen projectinstructies nalopen vink je af als de eigenaar zegt dat het gedaan is, want die staan niet op schijf.

Verplaats altijd via Claude, niet zelf in Finder of Verkenner: dan gaat de README mee.

## Stap 6: afsluiten

1. Wat in de review besloten wordt, zet je in de MEMORY van de HR Manager, of als afwijking in de README van de map waar het over gaat. Verhuist er kennis naar een ander bestand, dan stel je een verwijzing voor op een plek die altijd gelezen wordt. Wat daar al besloten is, vraag je niet opnieuw. Het rapport is het verslag; in de MEMORY komt geen verslag.
2. Meld in de chat wat open blijft. Staat de review nog niet als maandelijkse geplande taak, stel dat dan voor.

## Wat deze skill niet doet

- Geen inhoudelijk oordeel over bestanden (of een salespage goed is, of een Blueprint klopt). Alleen structuur, plek, naamgeving, meta-bestanden en actualiteit.
- Geen wijzigingen in About Me. Dat gebeurt in About Me Edits.
- Geen bulkacties. Zegt de eigenaar "doe alles maar", dan voer je blok A uit en leg je B en C alsnog per groep en per item voor.
