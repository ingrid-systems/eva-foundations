# Sjabloon voor het reviewrapport

Bestandsnaam: `Systeem-review-JJJJ-MM-DD.md`, in `Operations/Administratie/Output/Systeem/`. Vul alleen in wat je hebt gemeten of gelezen. Een sectie zonder bevindingen krijgt één regel: "Niets te melden."

```markdown
# Systeem-review [datum]

Gemeten: [aantal werkmappen], [aantal bestanden]
Vorige review: [datum of "eerste review"]
Standaardbestanden: [jouw versie] / [versie op GitHub]

## 1. Stand in één oogopslag

| Punt | Stand |
|---|---|
| Standaardbestanden actueel | [ja / nieuwere versie van datum] |
| Mappen die niet in de structuur horen | [aantal, bijv. 3x Claude outputs] |
| Werkmappen compleet (Output, Resources, README, MEMORY) | [x van y] |
| Losse bestanden in de root van een werkmap | [aantal werkmappen] |
| Output: bestanden ouder dan een maand | [aantal, in aantal werkmappen] |
| Voorstellen voor nieuwe submappen | [aantal] |
| MEMORY's met regels die er niet horen | [aantal] |
| Voorstellen en open punten ouder dan een maand | [aantal] |
| README's die een werkdocument zijn geworden | [aantal] |
| Regels die elkaar tegenspreken | [aantal] |
| Projecten 60+ dagen stil | [x van y] |
| Dubbele bestanden | [aantal] |
| Nog te legen _to_delete-mappen | [aantal] |

## 2. Opgelost sinds de vorige review
[Alleen als er een vorige review is: wat toen open stond en nu klopt.]

## 3. Standaardbestanden
[Zelfde versie: één regel. Nieuwere versie: per sectie in gewone taal wat er verandert, en eigen aanvullingen in jouw kopie apart.]

## 4. Bevindingen per hoofdmap
### Root
### About Me
### Aanbod
### Projecten
### Operations
### Inspiration
### Bronarchief
[Per map feitelijk wat afwijkt, met de mapnaam erbij. Bewuste afwijkingen uit een README noem je niet; hooguit in één zin onder "bewust anders".]

## 5. Output leegmaken
[Per werkmap een tabel: bestand, laatste wijziging, voorstel (vaste plek met pad / _to_delete / blijft staan).]

## 6. Geheugen
[Per MEMORY: wat er niet hoort of achterhaald is, en voorstellen en open punten om voor te leggen.]

## 7. Nieuwe submappen
[Per voorstel: werkmap, voorgestelde map, welke bestanden erin gaan, één zin waarom.]

## 8. Niet op schijf te zien
[De verschillen tussen Instructions for Claude en AGENTS.md, als die er is. Projectinstructies per medewerker nalopen staat met (zelf doen) op de afvinklijst.]

## 9. Voorgestelde acties

### Blok A: aanmaken en bijwerken (één akkoord op het blok)
### Blok B: verplaatsen en nieuwe submappen (akkoord per groep)
### Blok C: verwijderen (akkoord per item)
### Blok D: beslissingen

## 10. Afvinklijst
[Per werkmap één regel met een vakje. Vink af zodra de werkmap klaar is. Wat de eigenaar zelf moet doen staat als eigen regel met (zelf doen) bij de werkmap waar het hoort, en wordt afgevinkt zodra in de map te zien is dat het gedaan is; projectinstructies nalopen op het woord van de eigenaar.]
```

## Toon en lengte

Kort en feitelijk. De eigenaar wil weten wat er scheelt en wat de volgende stap is, niet hoe er gemeten is. Nederlands, geen em-dashes. Noem altijd de concrete map- of bestandsnaam: "een paar projecten" helpt niemand, "PROJECT - Opzet FB Ads en PROJECT - Analyse Suus AI" wel.
