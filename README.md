# EVA Foundations

Deze repo is de plugin-marketplace voor EVA Foundations van Ingrid Staal. Ook EVA HQ-klanten voegen deze marketplace toe. Je voegt de marketplace één keer toe, daarna installeer je de plugin en komen updates automatisch mee.

| Plugin | Wat het is |
|---|---|
| `eva-assistants` | De assistenten van het EVA-systeem. Nu: de MailBlue Assistant, die MailBlue (ActiveCampaign) voor je bedient via de koppelingen en zijn eigen structuurbestand `About Me/Systeem/mailblue.md` bijhoudt. |
| `eva-adviseurs` | De adviseurs van het EVA-systeem. Nu: de Businesscoach, die meedenkt over je business op basis van je coachversies, je CEO Kompas en je persoonlijke aanvulling in About Me. |
| `eva-system` | Gereedschap voor je eigen systeem. Nu: `project-opzet`, de skill waarmee je HR Manager een klus of een medewerker inricht: de werkmap, de functieomschrijving als paste-blok en de CLAUDE.md met vakregels. En `systeem-review` (@review), de maandelijkse review van je AI Library door je HR Manager. |
| `eva-tools` | Losse skills die elke medewerker kan gebruiken. Nu: `huisstijl`, die alles wat je visueel of opgemaakt laat maken on-brand houdt vanuit `About Me/Huisstijl`, en `scrape`, die live content van Instagram, YouTube, LinkedIn en Facebook Ads ophaalt via de Apify-koppeling. |

## Standaardbestanden

In `standaardbestanden/` staan de nieuwste versies van `HR-Manager-standaardregels.md` en `Rolprofielen.md`. Je hoeft ze niet zelf te downloaden: de maandelijkse review (`@review`) vergelijkt jouw kopie in `Operations/Administratie/Resources/` met deze versie en stelt voor om bij te werken.

## Installeren (Claude desktop-app of claude.ai)

1. Open **Customize** in de linker sidebar en ga naar **Plugins**.
2. Klik rechtsboven op **+ Add** en kies **Add marketplace**.
3. Plak: `https://github.com/ingrid-systems/eva-foundations`
4. Klik op **Install** bij de plugin die je nodig hebt (`eva-adviseurs`, `eva-assistants`, `eva-system`, `eva-tools`). Elke plugin installeer je apart; updates komen daarna vanzelf mee. Handmatig bijwerken: **+ Add** > **Manage marketplaces** > drie puntjes bij `eva-foundations` > **Check for updates**.

## Installeren (Claude Code)

```
/plugin marketplace add ingrid-systems/eva-foundations
/plugin install eva-adviseurs@ingrid-staal-eva-foundations
/plugin install eva-assistants@ingrid-staal-eva-foundations
/plugin install eva-system@ingrid-staal-eva-foundations
/plugin install eva-tools@ingrid-staal-eva-foundations
```

## Gebruiken

De MailBlue Assistant werkt pas als `About Me/Systeem/mailblue.md` bestaat. Dat structuurbestand maak je met de prompt uit de les "Je MailBlue Manager installeren"; de assistent leest het bij elke opdracht en werkt het zelf bij. Een assistent heeft geen werkmap: hij voert uit in MailBlue en past alleen zijn eigen structuurbestand aan.

De Businesscoach werkt in een chat of project met je complete AI Library gekoppeld. Hij leest bij elke vraag vers uit About Me:

- `About Me/Adviseurs/Businesscoach/Persoonlijke-aanvulling.md` (hoe jij advies wilt krijgen)
- `About Me/CEO_Kompas.md` (je jaardoelen, valkuilen en grenzen)
- `About Me/Blueprints/Coach/` (je coachversies; staan die er niet, dan leest hij `Blueprints/Origineel/`)

Roep hem aan met @coach of vraag gewoon om advies over je business. Hij adviseert, schrijft geen content en past niets aan in je mappen.

De project-opzet skill gebruik je in het project van je HR Manager, met je complete AI Library gekoppeld. Vraag "neem de [rol] aan" of "zet een nieuw project op"; de skill leest je algemene instructies (Instructions for Claude) en de Rolprofielen uit `Operations/Administratie/Resources/` en levert de functieomschrijving als paste-blok.

De huisstijl-skill leest je huisstijl uit `About Me/Huisstijl/HUISSTIJL.md`. Bestaat dat bestand nog niet, vraag dan in het project About Me Edits "richt mijn huisstijl in". Daarna past de skill je huisstijl toe zodra je iets visueels of opgemaakts laat maken, of roep hem aan met @huisstijl.

De scrape-skill werkt met de Apify-koppeling. Die zit niet in de plugin: je zet hem zelf aan bij je koppelingen. Plak daarna een link van Instagram, YouTube, LinkedIn of Facebook, of typ @scrape.

De systeem-review draai je in het project van je HR Manager, met je complete AI Library gekoppeld. Typ @review, of zet hem als maandelijkse geplande taak. Hij vergelijkt je standaardbestanden met de nieuwste versie hierboven, meet je map, schrijft een rapport in `Operations/Administratie/Output/Systeem/` en ruimt pas op na jouw akkoord.

## Een update publiceren

1. Pas het SKILL.md-bestand aan in `plugins/<plugin>/skills/<skill-naam>/`.
2. Hoog het versienummer op in **twee** bestanden, met dezelfde waarde:
   - `plugins/<plugin>/.claude-plugin/plugin.json`
   - `.claude-plugin/marketplace.json` (het `version`-veld bij de plugin-entry)
3. Commit en push.

Iedereen die de marketplace heeft toegevoegd, krijgt de nieuwe versie zonder iets te downloaden of opnieuw te uploaden.
