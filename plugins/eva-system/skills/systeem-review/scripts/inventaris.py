#!/usr/bin/env python3
"""
Inventarisatie van een AI Library volgens de EVA-structuur.

Gebruik:
    python3 inventaris.py "/pad/naar/AI Library" [--json uit.json]
        [--maand 30] [--stil 60] [--memory-regels 40] [--readme-kb 15] [--patroon 3] [--backup 28]

Het script meet en oordeelt niet. De weging tegen HR-Manager-standaardregels.md
en de afwijkingen die in README's staan, doet Claude.

Wat het meet:
- de hoofdmappen: About Me, Aanbod, Projecten, Operations, Inspiration, Bronarchief,
  plus losse bestanden en onbekende mappen in de root
- per werkmap: README.md, MEMORY.md, CLAUDE.md, Output/, Resources/, beheerder-regel,
  losse bestanden in de root, eigen submappen, stilstand
- MEMORY.md: regels bovenaan en onder de koppen ## Voorstellen en ## Open, en
  welke daarvan ouder zijn dan een maand; README.md: kB
- Output: losse bestanden en submappen die langer dan een maand niet zijn gewijzigd
- patronen: groepen bestanden met hetzelfde naamdeel die nog geen eigen submap hebben
- mappen die niet in de structuur horen (zoals 'Claude outputs'), dubbele bestanden
  (-1, (1), kopie, copy) met of zonder origineel, _to_delete-mappen
- AGENTS.md in de root en Operations/Team, About Me/Review/ als die bestaat
- backupmappen van de review ('_backup review JJJJ-MM-DD') en hun leeftijd
"""
import os, sys, json, time, argparse, re, hashlib
from collections import defaultdict

META = {"README.md", "MEMORY.md", "CLAUDE.md"}
IGNORE = {".DS_Store", "Thumbs.db", "desktop.ini", "Icon", "Icon\r"}
TO_DELETE = {"_to_delete", "_verwijderen"}
VREEMDE_MAPPEN = {"claude outputs", "claude output"}
GELAAGD = {"aanbod", "projecten"}            # met Actueel/Archief
CONTAINERS = {"aanbod", "projecten", "operations", "inspiration", "inspiratie"}
ABOUT_ME = {"about me", "over mij"}
BRONARCHIEF = {"bronarchief"}
LAGEN = {"actueel", "archief"}
STOPWOORDEN = {"de", "het", "een", "en", "van", "voor", "met", "in", "op", "the", "and", "for", "of", "to",
               "v1", "v2", "v3", "final", "def", "definitief", "concept", "nieuw", "new", "versie", "kopie", "copy"}
DUBBEL_ZEKER = re.compile(r"(\s?\(\d+\)|[\s_-]kopie(\s\d+)?|[\s_-]copy(\s\d+)?)$", re.I)
DUBBEL_MISSCHIEN = re.compile(r"(?<=[A-Za-z])-\d$")
BACKUP_RE = re.compile(r"^_backup review (\d{4}-\d{2}-\d{2})$", re.I)
DATUM_RE = re.compile(r"\d{4}[-_]?\d{2}[-_]?\d{2}|\d{1,2}[-_]\d{1,2}[-_]\d{2,4}")


def zichtbaar(n):
    return not n.startswith(".") and n not in IGNORE and not n.startswith("~$")


def ls(d):
    try:
        return sorted(x for x in os.listdir(d) if zichtbaar(x))
    except OSError:
        return []


def bestanden(d):
    out = []
    for dp, dn, fn in os.walk(d):
        dn[:] = [x for x in dn if zichtbaar(x)]
        for f in fn:
            if zichtbaar(f):
                p = os.path.join(dp, f)
                try:
                    out.append((p, os.stat(p).st_mtime))
                except OSError:
                    pass
    return out


def md5(p, limiet=50 * 1024 * 1024):
    try:
        if os.path.getsize(p) > limiet:
            return None
        h = hashlib.md5()
        with open(p, "rb") as fh:
            for blok in iter(lambda: fh.read(1 << 20), b""):
                h.update(blok)
        return h.hexdigest()
    except OSError:
        return None


def naamdeel(bestandsnaam):
    """Het herkenbare begin van een bestandsnaam, zonder datum, versie of extensie."""
    stam = os.path.splitext(bestandsnaam)[0]
    stam = DATUM_RE.sub(" ", stam)
    woorden = [w for w in re.split(r"[\s_\-\.\(\)]+", stam.lower()) if w and not w.isdigit()]
    woorden = [w for w in woorden if w not in STOPWOORDEN and len(w) > 1]
    return " ".join(woorden[:2]) if len(woorden) >= 2 else (woorden[0] if woorden else "")


class Inventaris:
    def __init__(self, root, a):
        self.root = os.path.abspath(root)
        self.a = a
        self.nu = time.time()
        self.alle_bestanden = []  # (rel, naam, grootte) voor dubbel-check
        self.r = {
            "root": self.root,
            "datum": time.strftime("%Y-%m-%d"),
            "instellingen": {"maand": a.maand, "stil": a.stil, "memory_regels": a.memory_regels,
                             "readme_kb": a.readme_kb, "patroon": a.patroon},
            "root_inhoud": ls(self.root),
            "root_bestanden": [],
            "root_onbekende_mappen": [],
            "root_agents_md": os.path.isfile(os.path.join(self.root, "AGENTS.md")),
            "about_me": None,
            "bronarchief": None,
            "containers": {},
            "werkmappen": [],
            "los_op_containerniveau": {},
            "vreemde_mappen": [],
            "dubbele_bestanden": [],
            "to_delete": [],
            "backups": [],
            "team": None,
            "claude_md": [],
        }

    def rel(self, p):
        return os.path.relpath(p, self.root)

    def dagen(self, mtime):
        return round((self.nu - mtime) / 86400)

    # ---------- doorlopend: vreemde mappen en _to_delete ----------
    def zoek_overal(self):
        for dp, dn, fn in os.walk(self.root):
            dn[:] = [x for x in dn if zichtbaar(x)]
            for d in dn:
                p = os.path.join(dp, d)
                if d.lower() in VREEMDE_MAPPEN:
                    fl = bestanden(p)
                    self.r["vreemde_mappen"].append({"pad": self.rel(p), "bestanden": [self.rel(f) for f, _ in fl]})
                if d.lower() in TO_DELETE:
                    self.r["to_delete"].append({"pad": self.rel(p), "aantal": len(bestanden(p))})
                mb = BACKUP_RE.match(d)
                if mb:
                    try:
                        leeftijd = round((self.nu - time.mktime(time.strptime(mb.group(1), "%Y-%m-%d"))) / 86400)
                    except ValueError:
                        leeftijd = None
                    self.r["backups"].append({"pad": self.rel(p), "aantal": len(bestanden(p)), "dagen": leeftijd})
            for f in fn:
                if not zichtbaar(f):
                    continue
                p = os.path.join(dp, f)
                try:
                    self.alle_bestanden.append((p, f, os.path.getsize(p)))
                except OSError:
                    pass
                if f == "CLAUDE.md":
                    self.r["claude_md"].append(self.rel(p))

    def dubbelen(self):
        per_map = defaultdict(dict)
        per_grootte = defaultdict(list)
        for p, f, g in self.alle_bestanden:
            per_map[os.path.dirname(p)][f] = p
            per_grootte[g].append(p)
        for p, f, g in self.alle_bestanden:
            stam, ext = os.path.splitext(f)
            m = DUBBEL_ZEKER.search(stam)
            zeker = bool(m)
            if not m:
                m = DUBBEL_MISSCHIEN.search(stam)
            if not m:
                continue
            orig_naam = stam[: m.start()].rstrip() + ext
            orig = per_map[os.path.dirname(p)].get(orig_naam)
            h = md5(p)
            elders = []
            if h:
                for q in per_grootte[g]:
                    if q != p and md5(q) == h:
                        elders.append(self.rel(q))
            # Een naam als 'carousel-2' is alleen verdacht als het origineel ernaast staat of de inhoud elders voorkomt
            if not zeker and not orig and not elders:
                continue
            self.r["dubbele_bestanden"].append({
                "pad": self.rel(p),
                "origineel_in_zelfde_map": self.rel(orig) if orig else None,
                "zelfde_inhoud_als_origineel": bool(orig and h and md5(orig) == h),
                "zelfde_inhoud_elders": elders[:5],
            })
        # Bestanden in een vreemde map: staat dezelfde inhoud elders?
        for vm in self.r["vreemde_mappen"]:
            detail = []
            for rel in vm["bestanden"]:
                p = os.path.join(self.root, rel)
                try:
                    g = os.path.getsize(p)
                except OSError:
                    continue
                h = md5(p)
                elders = [self.rel(q) for q in per_grootte[g] if q != p and h and md5(q) == h
                          and not any(v in self.rel(q).lower() for v in VREEMDE_MAPPEN)]
                naam_elders = [self.rel(q) for q, f, _ in self.alle_bestanden
                               if f == os.path.basename(p) and q != p
                               and not any(v in self.rel(q).lower() for v in VREEMDE_MAPPEN)]
                detail.append({"pad": rel, "zelfde_inhoud_elders": elders[:3],
                               "zelfde_naam_elders": naam_elders[:3]})
            vm["detail"] = detail

    # ---------- werkmap ----------
    def output_scan(self, outp):
        """Losse bestanden in Output en submappen van Output: leeftijd en patronen."""
        res = {"losse_bestanden": 0, "oud_los": [], "submappen": [], "patronen": []}
        losse = []
        for x in ls(outp):
            xp = os.path.join(outp, x)
            if os.path.isfile(xp):
                d = self.dagen(os.stat(xp).st_mtime)
                losse.append(x)
                if d >= self.a.maand:
                    res["oud_los"].append({"bestand": x, "dagen": d})
            elif os.path.isdir(xp):
                fl = bestanden(xp)
                nieuwste = max([m for _, m in fl], default=0)
                res["submappen"].append({"map": x, "bestanden": len(fl),
                                         "dagen_sinds_wijziging": self.dagen(nieuwste) if nieuwste else None})
        res["losse_bestanden"] = len(losse)
        res["patronen"] = self.patronen(losse, [s["map"] for s in res["submappen"]])
        return res

    def patronen(self, namen, bestaande_submappen):
        twee = defaultdict(list)
        een = defaultdict(list)
        for n in namen:
            k = naamdeel(n)
            if k:
                twee[k].append(n)
                een[k.split()[0]].append(n)
        groepen = {}
        gedekt = set()
        for w1, ns in een.items():
            subs = [k for k in twee if k.split()[0] == w1]
            if len(ns) >= self.a.patroon and len(subs) > 1:
                groepen[w1] = ns
                gedekt.update(subs)
        for k, ns in twee.items():
            if k not in gedekt:
                groepen[k] = ns
        sub_lc = [s.lower() for s in bestaande_submappen]
        uit = []
        for k, ns in sorted(groepen.items(), key=lambda kv: -len(kv[1])):
            if len(ns) < self.a.patroon:
                continue
            past_in = [s for s in bestaande_submappen if k.split()[0] in s.lower()]
            uit.append({"naamdeel": k, "aantal": len(ns), "bestanden": ns[:12],
                        "bestaande_submap_die_lijkt_te_passen": past_in[:3]})
        # Ook op extensie: veel beelden of decks los in Output
        ext = defaultdict(list)
        for n in namen:
            ext[os.path.splitext(n)[1].lower()].append(n)
        for e, ns in ext.items():
            if e in {".png", ".jpg", ".jpeg", ".webp", ".pptx", ".pdf", ".html", ".mp4", ".mov"} and len(ns) >= self.a.patroon * 3:
                uit.append({"soort": e, "aantal": len(ns), "bestanden": ns[:12]})
        return uit

    def werkmap(self, pad, container):
        inhoud = ls(pad)
        fl = bestanden(pad)
        nieuwste = max([m for _, m in fl], default=0)
        w = {
            "pad": self.rel(pad),
            "container": container,
            "README": "README.md" in inhoud,
            "MEMORY": "MEMORY.md" in inhoud,
            "CLAUDE": "CLAUDE.md" in inhoud,
            "Output": "Output" in inhoud,
            "Resources": "Resources" in inhoud,
            "losse_rootbestanden": [x for x in inhoud if os.path.isfile(os.path.join(pad, x)) and x not in META],
            "eigen_submappen": [x for x in inhoud if os.path.isdir(os.path.join(pad, x)) and x not in ("Output", "Resources")
                                and x.lower() not in TO_DELETE and not BACKUP_RE.match(x)],
            "bestanden": len(fl),
            "dagen_sinds_wijziging": self.dagen(nieuwste) if nieuwste else None,
        }
        naam = os.path.basename(pad)
        if naam != naam.strip() or "  " in naam:
            w["naamprobleem"] = "spatie aan begin of eind, of dubbele spatie in de mapnaam"
        binnen = [x for x in w["eigen_submappen"] if x.lower() in ABOUT_ME]
        if binnen:
            w["tweede_structuur"] = binnen[0]
        rp = os.path.join(pad, "README.md")
        if w["README"]:
            w["README_kb"] = round(os.path.getsize(rp) / 1024, 1)
            try:
                with open(rp, encoding="utf-8", errors="replace") as fh:
                    kop = fh.read(3000)
                m = re.search(r"^>\s*Beheerder:\s*([^.\n]+)", kop, re.M)
                w["beheerder"] = m.group(1).strip() if m else None
            except OSError:
                w["beheerder"] = None
        mp = os.path.join(pad, "MEMORY.md")
        if w["MEMORY"]:
            w["MEMORY_kb"] = round(os.path.getsize(mp) / 1024, 1)
            try:
                with open(mp, encoding="utf-8", errors="replace") as fh:
                    w.update(self.memory_scan(fh.read()))
            except OSError:
                pass
        if w["Output"]:
            w["output"] = self.output_scan(os.path.join(pad, "Output"))
        if w["losse_rootbestanden"]:
            w["patronen_in_root"] = self.patronen(w["losse_rootbestanden"], w["eigen_submappen"])
        return w

    def memory_scan(self, tekst):
        """Regels boven en onder de koppen ## Voorstellen en ## Open; regels daaronder ouder dan --maand dagen."""
        boven, onder, kop = [], [], None
        for r in tekst.splitlines():
            m = re.match(r"^#{2,}\s*(voorstellen|open)\b", r.strip(), re.I)
            if m:
                kop = m.group(1).lower()
                continue
            if kop and re.match(r"^#{1,2}\s", r.strip()):
                kop = None
            if r.strip().startswith(("-", "*")):
                (onder if kop else boven).append((kop, r))
        oud = []
        for k, r in onder:
            m = re.search(r"(\d{4})-(\d{2})-(\d{2})", r[:40])
            if not m:
                continue
            try:
                t = time.mktime(time.strptime(m.group(0), "%Y-%m-%d"))
            except ValueError:
                continue
            if (self.nu - t) / 86400 >= self.a.maand:
                oud.append(f"[{k}] {r[:120]}")
        return {
            "MEMORY_regels": len(boven) + len(onder),
            "MEMORY_regels_besluiten": len(boven),
            "MEMORY_koppen": bool(re.search(r"^#{2,}\s*(voorstellen|open)\b", tekst, re.I | re.M)),
            "MEMORY_voorstellen": sum(1 for k, _ in onder if k == "voorstellen"),
            "MEMORY_open": sum(1 for k, _ in onder if k == "open"),
            "MEMORY_oud_onder": oud[:15],
        }

    # ---------- containers ----------
    def container(self, naam):
        cp = os.path.join(self.root, naam)
        inhoud = ls(cp)
        info = {"werkmappen": 0, "lagen": [x for x in inhoud if x.lower() in LAGEN]}
        los = []
        if naam.lower() in GELAAGD:
            for laag in info["lagen"]:
                lp = os.path.join(cp, laag)
                for x in ls(lp):
                    xp = os.path.join(lp, x)
                    if os.path.isdir(xp):
                        if laag.lower() == "actueel" or naam.lower() == "projecten":
                            self.r["werkmappen"].append(self.werkmap(xp, f"{naam}/{laag}"))
                            info["werkmappen"] += 1
                    else:
                        los.append(f"{laag}/{x}")
            for x in inhoud:
                if x.lower() not in LAGEN:
                    los.append(x + ("/" if os.path.isdir(os.path.join(cp, x)) else ""))
        else:
            for x in inhoud:
                xp = os.path.join(cp, x)
                if os.path.isdir(xp):
                    if naam.lower() == "operations" and x.lower() == "team":
                        self.team(xp)
                        continue
                    self.r["werkmappen"].append(self.werkmap(xp, naam))
                    info["werkmappen"] += 1
                else:
                    los.append(x)
        if los:
            self.r["los_op_containerniveau"][naam] = los
        self.r["containers"][naam] = info

    def team(self, tp):
        leden = []
        for x in ls(tp):
            xp = os.path.join(tp, x)
            if os.path.isdir(xp):
                leden.append({"rol": x, "AGENTS_md": os.path.isfile(os.path.join(xp, "AGENTS.md")),
                              "overig": [y for y in ls(xp) if y != "AGENTS.md"]})
        self.r["team"] = {"pad": self.rel(tp), "leden": leden,
                          "losse_bestanden": [x for x in ls(tp) if os.path.isfile(os.path.join(tp, x))]}

    def about_me(self, naam):
        ap = os.path.join(self.root, naam)
        inhoud = ls(ap)
        bp = next((x for x in inhoud if x.lower() == "blueprints"), None)
        blueprints = {d: len(bestanden(os.path.join(ap, bp, d))) for d in ls(os.path.join(ap, bp))
                      if os.path.isdir(os.path.join(ap, bp, d))} if bp else {}
        review = None
        if "Review" in inhoud:
            rp = os.path.join(ap, "Review")
            review = {"te_verwerken": len([x for x in ls(rp) if os.path.isfile(os.path.join(rp, x))]),
                      "verwerkt": len(bestanden(os.path.join(rp, "Verwerkt"))) if "Verwerkt" in ls(rp) else 0}
        self.r["about_me"] = {
            "naam": naam,
            "inhoud": inhoud,
            "BRAND": "BRAND.md" in inhoud,
            "README": "README.md" in inhoud,
            "MEMORY": "MEMORY.md" in inhoud,
            "MEMORY_regels": self.tel_regels(os.path.join(ap, "MEMORY.md")),
            "blueprints": blueprints,
            "review": review,
        }

    def bronarchief(self, naam):
        bp = os.path.join(self.root, naam)
        inhoud = ls(bp)
        self.r["bronarchief"] = {"naam": naam, "README": "README.md" in inhoud, "MEMORY": "MEMORY.md" in inhoud,
                                 "MEMORY_regels": self.tel_regels(os.path.join(bp, "MEMORY.md")),
                                 "reeksen": [x for x in inhoud if os.path.isdir(os.path.join(bp, x))]}

    def tel_regels(self, p):
        try:
            with open(p, encoding="utf-8", errors="replace") as fh:
                return sum(1 for r in fh if r.strip().startswith(("-", "*")))
        except OSError:
            return None

    def run(self):
        for x in self.r["root_inhoud"]:
            p = os.path.join(self.root, x)
            lc = x.lower()
            if os.path.isfile(p):
                self.r["root_bestanden"].append(x)
            elif lc in ABOUT_ME:
                self.about_me(x)
            elif lc in BRONARCHIEF:
                self.bronarchief(x)
            elif lc in CONTAINERS:
                self.container(x)
            else:
                self.r["root_onbekende_mappen"].append(x)
        self.zoek_overal()
        self.dubbelen()
        return self.r

    # ---------- samenvatting ----------
    def print(self):
        r, a = self.r, self.a
        print(f"AI LIBRARY: {r['root']}   ({r['datum']})")
        print(f"Root: {', '.join(r['root_inhoud'])}")
        if r["root_bestanden"]:
            print(f"  Losse bestanden in de root: {r['root_bestanden']}")
        if r["root_onbekende_mappen"]:
            print(f"  Mappen buiten de structuur: {r['root_onbekende_mappen']}")
        print(f"  AGENTS.md in de root: {'ja' if r['root_agents_md'] else 'nee'}")
        am = r["about_me"]
        if am:
            print(f"About Me: BRAND.md {'ja' if am['BRAND'] else 'ONTBREEKT'}, README {'ja' if am['README'] else 'nee'}, "
                  f"MEMORY {am['MEMORY_regels'] if am['MEMORY'] else 'nee'} regels, Blueprints {am['blueprints'] or 'geen'}"
                  + (f", Review te verwerken {am['review']['te_verwerken']}" if am["review"] else ""))
        else:
            print("About Me: NIET GEVONDEN")
        if r["bronarchief"]:
            b = r["bronarchief"]
            print(f"Bronarchief: README {'ja' if b['README'] else 'nee'}, MEMORY {b['MEMORY_regels'] if b['MEMORY'] else 'nee'} regels, {len(b['reeksen'])} reeksen")
        for n, i in r["containers"].items():
            print(f"{n}: {i['werkmappen']} werkmappen" + (f", lagen {i['lagen']}" if i["lagen"] else ""))
        if r["los_op_containerniveau"]:
            print(f"Los op containerniveau: {json.dumps(r['los_op_containerniveau'], ensure_ascii=False)}")
        if r["team"]:
            print(f"Operations/Team: {[(l['rol'], 'AGENTS.md' if l['AGENTS_md'] else 'GEEN AGENTS.md') for l in r['team']['leden']]}")
        print()
        print(f"{'werkmap':60} R M C O Rs  best  stil  MEM(rgl)  READMEkb  beheerder")
        for w in r["werkmappen"]:
            f = lambda k: "x" if w[k] else "."
            print(f"{w['pad'][:60]:60} {f('README')} {f('MEMORY')} {f('CLAUDE')} {f('Output')} {f('Resources')}  "
                  f"{w['bestanden']:4}  {str(w['dagen_sinds_wijziging']):>4}  {str(w.get('MEMORY_regels', '-')):>8}  "
                  f"{str(w.get('README_kb', '-')):>8}  {w.get('beheerder') or '-'}")
        print()
        for w in r["werkmappen"]:
            regels = []
            if w.get("tweede_structuur"):
                regels.append(f"TWEEDE STRUCTUUR: bevat zelf {w['tweede_structuur']}")
            if w.get("naamprobleem"):
                regels.append(f"NAAM: {w['naamprobleem']}")
            if "/Archief" in w["container"]:
                if regels:
                    print(f"- {w['pad']} (archief)")
                    for x in regels:
                        print(f"    {x}")
                continue
            if w["losse_rootbestanden"]:
                regels.append(f"losse bestanden in de root: {w['losse_rootbestanden'][:8]}")
            if w["eigen_submappen"]:
                regels.append(f"eigen submappen: {w['eigen_submappen'][:8]}")
            if w.get("MEMORY_regels_besluiten", 0) > a.memory_regels:
                regels.append(f"MEMORY {w['MEMORY_regels_besluiten']} regels bovenaan ({w['MEMORY_kb']} kB)"
                              + ("" if w.get("MEMORY_koppen") else ", geen koppen Voorstellen of Open"))
            if w.get("MEMORY_oud_onder"):
                regels.append(f"MEMORY: {len(w['MEMORY_oud_onder'])} voorstellen of open punten ouder dan {a.maand} dagen")
            if w.get("README_kb", 0) > a.readme_kb:
                regels.append(f"README {w['README_kb']} kB")
            o = w.get("output")
            if o:
                if o["oud_los"]:
                    regels.append(f"Output: {len(o['oud_los'])} losse bestanden ouder dan {a.maand} dagen")
                for p in o["patronen"]:
                    regels.append(f"PATROON in Output: {p.get('naamdeel') or p.get('soort')} x{p['aantal']}"
                                  + (f" (lijkt te passen in {p['bestaande_submap_die_lijkt_te_passen']})" if p.get("bestaande_submap_die_lijkt_te_passen") else ""))
            for p in w.get("patronen_in_root", []):
                regels.append(f"PATROON in root: {p.get('naamdeel') or p.get('soort')} x{p['aantal']}")
            if regels:
                print(f"- {w['pad']}")
                for x in regels:
                    print(f"    {x}")
        if r["vreemde_mappen"]:
            print("\nMappen die niet in de structuur horen:")
            for v in r["vreemde_mappen"]:
                print(f"  {v['pad']} ({len(v['bestanden'])} bestanden)")
        if r["dubbele_bestanden"]:
            print(f"\nMogelijke dubbele bestanden: {len(r['dubbele_bestanden'])}")
            for d in r["dubbele_bestanden"][:25]:
                print(f"  {d['pad']}  origineel ernaast: {'ja' if d['origineel_in_zelfde_map'] else 'nee'}"
                      f"{', zelfde inhoud' if d['zelfde_inhoud_als_origineel'] else ''}")
        oude_backups = [b for b in r["backups"] if (b["dagen"] or 0) >= a.backup]
        if oude_backups:
            print(f"\nBackupmappen ouder dan {a.backup} dagen: {[(b['pad'], b['aantal']) for b in oude_backups]}")
        if r["to_delete"]:
            print(f"\n_to_delete-mappen: {[(t['pad'], t['aantal']) for t in r['to_delete']]}")
        print(f"\nCLAUDE.md-bestanden: {len(r['claude_md'])}")


def main():
    ap = argparse.ArgumentParser(description="Inventarisatie van een AI Library")
    ap.add_argument("root")
    ap.add_argument("--json")
    ap.add_argument("--maand", type=int, default=30, help="dagen waarna een Output-bestand op de opruimlijst komt")
    ap.add_argument("--stil", type=int, default=60, help="dagen zonder wijziging waarna een project stil heet")
    ap.add_argument("--memory-regels", type=int, default=40)
    ap.add_argument("--readme-kb", type=float, default=15)
    ap.add_argument("--patroon", type=int, default=3, help="minimaal aantal bestanden voor een patroon")
    ap.add_argument("--backup", type=int, default=28, help="dagen waarna een backupmap van de review weg mag")
    a = ap.parse_args()
    if not os.path.isdir(a.root):
        sys.exit(f"Map niet gevonden: {a.root}")
    inv = Inventaris(a.root, a)
    inv.run()
    inv.print()
    if a.json:
        with open(a.json, "w", encoding="utf-8") as fh:
            json.dump(inv.r, fh, indent=1, ensure_ascii=False)
        print(f"\nJSON: {a.json}")


if __name__ == "__main__":
    main()
