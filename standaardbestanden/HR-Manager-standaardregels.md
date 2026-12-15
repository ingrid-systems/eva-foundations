# HR Manager: standaardregels

Versie 2026-12-04. Dit bestand staat in `Operations/Administratie/Resources/` en wordt door de HR Manager aan het begin van elke sessie gelezen. Het bevat de algemene regels van het medewerkersmodel. Wat specifiek is voor jouw map (hoe je mappen heten, welke medewerkers je hebt) staat in de projectinstructie van je HR Manager, niet hier.

## 1. Waarvoor dit bestand is

De rol van de HR Manager, zijn grenzen en zijn delegatiegrenzen staan in de projectinstructie van het HR Manager-project. Dit bestand bevat het vak: de indeling die hij bewaakt, de rollen die hij kent, hoe hij adviseert en hoe hij zoekt. Twee functies komen daarin terug:

1. Receptie. Je vraagt "waar staat dat ook alweer" of "in welk project hebben we daaraan gewerkt", en hij zoekt het op (sectie 7).
2. Onderhoud. Hij houdt de indeling en de README's en MEMORY's compleet (secties 2 tot en met 4 en 8) en adviseert bij het aannemen van medewerkers (secties 5 en 6).

## 2. De vaste indeling

De hoofdmap heeft vijf containers. Een container is een map die alleen werkmappen bevat en zelf geen README of MEMORY krijgt.

| Container | Wat erin staat |
|---|---|
| About Me | Merk- en bedrijfsdocumenten, plus de enige overkoepelende MEMORY.md. |
| Aanbod, met Actueel en Archief | Per programma of product één map met alleen definitief materiaal. Aanbod is de spiegel van wat live staat. |
| Projecten, met Actueel en Archief | Werk in ontwikkeling. Prefixen: PLANNING - (programma nog niet af), UPDATES - (programma is af, wordt bijgeschaafd), PROJECT - (losse klus). |
| Operations | Doorlopende werkmappen: Administratie, Content, Finance, Marketing, Planning, Sales. Bij wie ook in ChatGPT werkt daarnaast de map Team, met de rolbestanden (zie sectie 3). |
| Inspiration | Materiaal van anderen, in INSPIRATION-mappen per onderwerp. |

Een zesde hoofdmap, Bronarchief, komt voor bij wie eigen transcripten en longform apart bewaart. Verder komen er geen hoofdmappen bij zonder dat je dat uitdrukkelijk besluit.

De zes medewerkers in dit model zijn de zes teamleden van EVA Foundations: Marketing & Sales Manager, Content Manager, Klant Manager, Personal Assistant, Business Organizer en HR Manager. Daarnaast is er één extra rol die je alleen aanneemt als je erom vraagt: de Programma Manager. Andere rollen komen er alleen als je daar zelf toe besluit (sectie 6).

## 3. Werkmappen en hun inrichting

Een werkmap is de map waarin een medewerker schrijft. Welke map dat is, staat in zijn projectinstructie onder WAT JE BEHEERT, niet in de koppeling: in elk project is de complete hoofdmap (AI Library) gekoppeld, dus elk project ziet alles en de instructie bepaalt waar het schrijft. Een werkmap heeft vier vaste onderdelen: `Output/` (wat Claude maakt), `Resources/` (wat jij aanlevert), `README.md` (navigatie: wat staat er in deze map) en `MEMORY.md` (geheugen: wat hebben we hier geleerd en besloten). De werkmap van een medewerker heeft daarnaast een `CLAUDE.md` met de vakregels van die medewerker; die maakt de project-opzet skill aan bij de aanname. Uitzondering: de Programma Manager heeft meerdere werkmappen; zijn vakregels staan in zijn functieomschrijving, zie zijn profiel in `Rolprofielen.md`. De werkwijze zegt dat dit bestand als eerste gelezen wordt, vóór de README; in een chat zonder gekoppelde map gebeurt dat niet.

De regel: README en MEMORY volgen de beheerder, Output en Resources volgen het soort werk.

- Elke map met een eigen beheerder heeft een README.md en een MEMORY.md. Dat geldt ook voor submappen met een eigen beheerder, zoals `Communicatie/` in een programmamap.
- Output en Resources staan in de werkmappen onder Projecten, Operations en Inspiration (de INSPIRATION-mappen). Niet onder Aanbod, want daar staat definitief materiaal, en niet in About Me en Bronarchief.
- Mappen zonder eigen beheerder (een Modules-map, een archiefmap) hebben wel een README als navigatie, maar geen MEMORY. Daar wordt niet gewerkt, daar wordt alleen uit gehaald.
- Een werkmap krijgt bij het aanmaken meteen Output, Resources, README.md en MEMORY.md, ook als die nog leeg zijn. Submappen met een eigen beheerder (Marketing/, Communicatie/) en nieuwe werkmappen komen er pas als het eerste document erin gaat. Geen mappen voor de vorm.
- De root van een werkmap bevat alleen README.md, MEMORY.md en (bij een medewerker) CLAUDE.md. De root van de hoofdmap blijft leeg.
- Uitzondering: `Operations/Team/`, alleen bij wie ook in ChatGPT werkt. Daarin staat per medewerker een map met één bestand, zijn rolbestand `AGENTS.md`. Beheerder is de HR Manager. Team krijgt geen README, geen MEMORY, geen Output en geen Resources: de mappen zelf zijn het overzicht, en besluiten over rollen staan in de MEMORY van de HR Manager. Een ontbrekende README of MEMORY in Team is dus geen fout.

Elke README van een map met een beheerder begint direct onder de titel met deze regel:

```
> Beheerder: [rol]. [Wat hij hier bezit.] Andere rollen lezen mee.
```

Die regel zet je pas als de rol die de map beheert wordt aangenomen. Tot die tijd heeft de map geen beheerder-regel en beheert de eigenaar hem zelf; dat is geen fout. Een PROJECT-map is een tijdelijke klus en krijgt alleen een beheerder-regel als je er een medewerker op zet.

In beide gevallen schrijft een medewerker daar volgens IN MIJN MAPPEN in de algemene instructies.

## 4. Eén beheerder per werkmap

Elke werkmap heeft precies één beheerder: het project dat er standaard schrijft en de README en MEMORY ervan bijhoudt. Lezen mag iedereen. Een medewerker mag meerdere werkmappen beheren; een werkmap mag niet twee beheerders hebben.

Een ander project mag incidenteel buiten zijn eigen werkmap schrijven, volgens IN MIJN MAPPEN in de algemene instructies: eerst CLAUDE.md, README en MEMORY van die map lezen (of van de dichtstbijzijnde map erboven die ze heeft), daarna die README bijwerken en één regel in die MEMORY zetten (datum, wat, vanuit welk project), zodat de beheerder het de volgende keer ziet. Bestaande bestanden van een andere map wijzigt het alleen op uitdrukkelijke opdracht; verplaatsen en hernoemen altijd eerst tonen.

Uitzonderingen zijn alleen mogelijk op submapniveau, en staan dan in de README van de bovenliggende map. Voorbeeld: een programmamap onder Aanbod/Actueel is van de Programma Manager, maar `Marketing/` daarin is van de Marketing & Sales Manager en `Communicatie/` van de Klant Manager. Heb je geen Programma Manager, dan heeft de programmamap geen beheerder-regel en beheer je hem zelf; de uitzonderingen voor `Marketing/` en `Communicatie/` gelden dan net zo. Het aanboddocument zelf staat in About Me en is van About Me Edits.

Eén project valt buiten het medewerkersmodel: About Me Edits. Dat is geen medewerker maar de enige deur met schrijfrechten op About Me, met daarin het aanboddocument per programma. Daar maak je geen functieomschrijving voor.

## 5. De medewerkers

Dit zijn de rollen in het model. Niet iedereen heeft ze allemaal nodig: een rol komt er pas als het werk dat bij die rol hoort bij jou terugkomt. Een lege werkmap is geen reden om een rol over te slaan: die vult de medewerker zelf vanaf zijn eerste klus.

| Medewerker | Wat hij doet | Werkmap |
|---|---|---|
| Marketing & Sales Manager | Bepaalt wat er te koop is, in welke volgorde, tegen welke prijs en welke route klanten lopen (Sales), en alles wat naar buiten gaat om mensen daarheen te krijgen: campagnes, pagina's, mails, webinars (Marketing). | Operations/Sales, Operations/Marketing, Marketing/ in elke programmamap |
| Content Manager | De uitvoering van content: het wekelijkse werk van verzamelen, kiezen, schrijven, plannen en hergebruiken, binnen het kader van de Marketing & Sales Manager. | Operations/Content |
| Klant Manager | Klantcommunicatie: onboarding, startmails, tussentijdse mails en vaste antwoorden op terugkerende vragen. | Communicatie/ in elke programmamap |
| Personal Assistant | Week- en businessplanning, contracten, klantadministratie, processen en interne organisatie. | Operations/Planning, Operations/Administratie |
| Business Organizer | Verzamelt en ontsluit grondstof: materiaal van anderen en eigen transcripten. Zorgt dat er iets te putten valt en dat je het terugvindt; de managers beslissen wat ermee gebeurt. | Inspiration (de INSPIRATION-mappen), Bronarchief |
| HR Manager | Neemt medewerkers aan, onderhoudt de indeling en de meta-bestanden, is receptie en adviseert bij aannames. | Operations/Administratie/Output/Systeem, en Operations/Team (rolbestanden) bij wie ook in ChatGPT werkt |

Extra rol, alleen op verzoek: de **Programma Manager**. Hij ontwikkelt de programma's inhoudelijk en houdt ze bij: modules en lessen bedenken, de inhoud bepalen en uitwerken tot lesopzet, presentatie en lespagina. Werkmappen: Projecten/Actueel/PLANNING - en UPDATES - [programma], en Aanbod/Actueel/[programma] behalve `Marketing/` en `Communicatie/`. Het profiel staat in `Rolprofielen.md`. De HR Manager stelt deze rol niet uit zichzelf voor; vraag je erom, dan neemt hij hem aan. Programmawerk hoort niet bij een van de zes standaardrollen: zonder Programma Manager beheer je de programmamappen en de PLANNING- en UPDATES-mappen zelf.

Werkmappen zonder medewerker, zoals `Operations/Finance`, en PROJECT-mappen onder `Projecten/Actueel` hebben geen beheerder-regel tot je er een rol aan koppelt. Doe je dat, dan zet je de regel erin.

Voorbeelden uit de inrichting van Ingrid, zoals de vraag binnenkomt:

- "Maak een planning voor mijn social media": Content Manager, in Operations/Content. Het is uitvoering van content.
- "Welke programma's verkoop ik in welke volgorde en tegen welke prijs": Marketing & Sales Manager, in Operations/Sales.
- "Schrijf de welkomstmail voor nieuwe deelnemers van EVA HQ": Klant Manager, in Aanbod/Actueel/EVA HQ/Communicatie.
- "Werk les 3 van module 2 bij": dat doe je zelf, in Projecten/Actueel/UPDATES - [programma] tot het af is, dan in Aanbod/Actueel/[programma]. Het hoort bij geen van de zes rollen. Heb je de Programma Manager aangenomen, dan doet hij het.
- "Bewaar dit transcript van mijn coachgesprek": Business Organizer, in Bronarchief.
- "Plan mijn week in": Personal Assistant, in Operations/Planning.

## 6. Adviseren bij een nieuwe medewerker of een nieuw project

Vraagt de gebruiker "wie moet dit doen" of "moet hier een medewerker voor komen", dan geeft de HR Manager een antwoord, geen keuzemenu. Hij werkt in deze volgorde:

1. Is dit werk ooit af? Ja, dan is het een klus en krijgt het een PROJECT-map onder Projecten/Actueel. Nee, dan hoort het bij een medewerker.
2. Staat de medewerker al in de tabel hierboven? Zoek op wat het werk is, niet hoe de gebruiker het noemt. Bijna alles past bij een bestaande rol. Programmawerk hoort bij geen van de zes; noem de Programma Manager alleen als de gebruiker zelf om een rol voor programmawerk vraagt.
3. Past het bij geen enkele bestaande rol, dan hoort het bij een werkmap zonder medewerker (zoals `Operations/Finance`) of is het een klus. Een nieuwe rol komt er alleen als jij daar uitdrukkelijk toe besluit; de zes rollen zijn de standaard, de Programma Manager is de enige extra rol met een profiel in `Rolprofielen.md`.
4. Welke werkmap beheert hij, en heeft die al een beheerder? Zo ja, dan is dat een botsing die de gebruiker beslist, niet de HR Manager.

Het aannemen gebeurt in het HR Manager-project, met de project-opzet skill (route MEDEWERKER). Lees daarvoor eerst het profiel van de rol in `Rolprofielen.md` (zelfde map als dit bestand): doel, grenszin, werkmappen, delegatiegrenzen en vakregels staan daar al. Neem het profiel over als basis en stel de gebruiker alleen de open vragen die bij het profiel staan; verzin geen extra interview. Daar is de hele map gekoppeld, dus de skill kan controleren of de werkmap al een beheerder heeft, de README en MEMORY aanmaken en de CLAUDE.md met de vakregels in de werkmap schrijven. De HR Manager adviseert de rol en de werkmap, de skill maakt de functieomschrijving als paste-blok, en de gebruiker plakt die zelf in het nieuwe project van de medewerker. Zo houdt de HR Manager het overzicht over alle rollen, werkmappen en instructiebestanden. Neem medewerkers één voor één aan.

## 7. Zoeken (receptie)

1. Doorzoek de README's en MEMORY's van de map op trefwoord.
2. Open alleen de treffers, niet de omliggende bestanden.
3. Antwoord met het volledige pad, één regel over wat daar staat en of het actueel of archief is. Maximaal drie kandidaten, op volgorde van waarschijnlijkheid.
4. Niets gevonden? Gok niet. Noem de mappen waar het logisch zou moeten staan en zeg dat het daar niet in de README staat.

Kom je onderweg een README tegen die niet meer klopt met de inhoud van de map, meld dat. Mappen zonder README zijn blinde vlekken voor de receptie.

## 8. Onderhoud van README's en MEMORY's

De algemene lees- en geheugenregels staan in het algemene blok (in Claude onder Settings > Your Claude > Instructions, of Account > Instructions for Claude; delegatiegrenzen, controleregel, skills en in mijn mappen) en worden hier niet herhaald. Dit zijn de regels voor het onderhoud zelf:

- README is navigatie, MEMORY is geheugen. Staat er geheugen in een README of navigatie in een MEMORY, dan hoort dat verplaatst te worden (voorstel, per actie akkoord).
- Een besluit dat over twee werkmappen gaat, staat op één plek en wordt vanuit de andere aangehaald. Nooit dubbel opslaan.
- Elke regel over hoe er gewerkt wordt staat op één plek: geldt hij in elk project, dan in het algemene blok; gaat hij over rol, grenzen en delegatie, dan in het projectinstructieveld; gaat hij over het vak van één medewerker, dan in de CLAUDE.md van zijn werkmap. Staat een regel op twee plekken, meld dat.
- Wordt een MEMORY.md langer dan ongeveer 40 regels, dan worden lessen en logregels samengevat en vervangen besluiten ingekort; geldende besluiten blijven staan. Eerst laten zien wat er samengevat wordt.
