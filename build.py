#!/usr/bin/env python3
"""Generate plasmid pages + circular SVG maps for the plasmids repo."""
import math, pathlib, html

ROOT = pathlib.Path(__file__).parent

COLORS = {
    "selection": "#e4572e", "origin": "#2a9d8f", "promoter": "#f2b705",
    "cloning": "#7b5ea7", "tag": "#3a86ff", "reporter": "#38b000",
    "regulatory": "#ef476f", "other": "#8d99ae",
}

# features: (label, start, end, category, function)  coordinates approximate/schematic
PLASMIDS = [
 dict(slug="pbr322", name="pBR322", size=4361, type="Cloning vector (classic)",
      host="E. coli", selection="Ampicillin + tetracycline", copy="Medium (~15-20/cell)",
      summary="One of the first widely used E. coli cloning vectors (Bolivar & Rodriguez, 1977). Two selectable markers with unique restriction sites inside them allow insertional inactivation screening.",
      features=[
        ("tetA (TcR)",86,1276,"selection","Tetracycline efflux pump; confers tetracycline resistance. BamHI/SalI sites inside allow insertional inactivation."),
        ("rop",1915,2106,"regulatory","Rop protein restrains replication, keeping copy number moderate."),
        ("pMB1 ori",2534,3122,"origin","ColE1/pMB1-type origin of replication."),
        ("bla (AmpR)",3293,4153,"selection","TEM-1 beta-lactamase; confers ampicillin resistance. PstI site inside allows insertional inactivation."),
      ],
      notes=["Over 40 unique restriction sites; no MCS/polylinker and no blue/white screening - screening is by insertional inactivation and replica plating.",
             "Ancestor of many later vectors: its bla gene and pMB1 origin live on in pUC, pET and many other backbones."],
      sources=[("Wikipedia - pBR322","https://en.wikipedia.org/wiki/PBR322")]),
 dict(slug="puc19", name="pUC19", size=2686, type="High-copy cloning vector",
      host="E. coli", selection="Ampicillin", copy="High (500-700/cell)",
      summary="Small, very high-copy cloning vector for propagating and sequencing DNA inserts, with blue/white screening. Not an expression vector.",
      features=[
        ("lac promoter/operator",110,190,"promoter","Drives lacZ-alpha expression; IPTG-inducible in lacIq hosts."),
        ("lacZ-alpha + MCS",190,470,"cloning","Alpha-peptide of beta-galactosidase with the multiple cloning site inside it; insertion disrupts alpha-complementation (blue/white screening on X-gal/IPTG). MCS sites include EcoRI, SacI, KpnI, SmaI, BamHI, XbaI, SalI, PstI, HindIII."),
        ("pMB1 ori (mutated)",800,1450,"origin","pMB1 origin without rop and with a copy-up mutation: very high copy number."),
        ("bla (AmpR)",1600,2500,"selection","Beta-lactamase; ampicillin selection."),
      ],
      notes=["Differs from pUC18 only in the orientation of the MCS.",
             "Needs a host with lacZ-delta-M15 (e.g. DH5alpha, JM109) for blue/white screening."],
      sources=[("Thermo Fisher - pUC19","https://www.thermofisher.com/order/catalog/product/SD0061")]),
 dict(slug="pbluescript-ii-sk-plus", name="pBluescript II SK(+)", size=2961, type="Phagemid cloning / sequencing vector",
      host="E. coli", selection="Ampicillin", copy="High",
      summary="pUC-derived phagemid with a 21-site polylinker flanked by T3 and T7 promoters, for cloning, sequencing, in vitro transcription and single-stranded DNA rescue.",
      features=[
        ("f1 origin (+)",3,458,"origin","Filamentous phage origin; with helper phage, sense-strand ssDNA can be rescued."),
        ("T7 promoter",626,644,"promoter","In vitro transcription / sequencing primer site on one side of the MCS."),
        ("MCS (21 sites)",653,760,"cloning","Extensive polylinker inside lacZ-alpha; SK orientation = SacI closest to the lacZ promoter."),
        ("T3 promoter",772,790,"promoter","In vitro transcription from the opposite strand."),
        ("lac promoter + lacZ-alpha",800,1050,"reporter","Blue/white screening in lacZ-delta-M15 hosts."),
        ("ColE1 ori",1158,1825,"origin","Plasmid origin of replication."),
        ("bla (AmpR)",1973,2833,"selection","Ampicillin selection."),
      ],
      notes=["GenBank X52328.1. Excised from lambda ZAPII.",
             "BssHII sites flank the promoters/MCS so insert plus promoters can be excised for gene mapping."],
      sources=[("Addgene vector database","https://www.addgene.org/vector-database/1946/")]),
 dict(slug="pgem-t-easy", name="pGEM-T Easy", size=3015, type="TA cloning vector for PCR products",
      host="E. coli", selection="Ampicillin", copy="High",
      summary="Linearised vector with single 3'-T overhangs for direct cloning of PCR products made with Taq-type polymerases (TA cloning), with blue/white screening.",
      features=[
        ("lac promoter/operator",210,264,"promoter","Controls lacZ-alpha expression for blue/white screening."),
        ("lacZ-alpha",284,667,"reporter","Alpha-peptide; insertional inactivation gives white colonies on X-gal/IPTG."),
        ("SP6 promoter",306,324,"promoter","In vitro transcription from one strand."),
        ("MCS + 3'-T overhangs",336,454,"cloning","Insertion site for PCR products; flanked by EcoRI, BstZI and NotI sites for insert release."),
        ("T7 promoter",462,480,"promoter","In vitro transcription from the opposite strand."),
        ("f1 origin",644,1099,"origin","Single-stranded DNA production with helper phage."),
        ("bla (AmpR)",1282,2142,"selection","Ampicillin selection (with its promoter at 1177-1281)."),
        ("pUC-type ori",2200,2900,"origin","High-copy plasmid origin."),
      ],
      notes=["Supplied linearised (EcoRV cut + T added); the EcoRV site is not recovered after insert ligation.",
             "Works best with PCR products carrying 3'-A overhangs; proofreading polymerases need an A-tailing step first."],
      sources=[("Promega pGEM-T Easy manual (protocols.io)","https://www.protocols.io/view/pcr-cloning-with-blue-white-selection-and-easy-ins-t89erz6.html")]),
 dict(slug="pet-28a-plus", name="pET-28a(+)", size=5369, type="Bacterial protein expression vector",
      host="E. coli BL21(DE3) for expression", selection="Kanamycin", copy="Medium (pBR322 ori)",
      summary="Workhorse T7 expression vector: IPTG-induced T7 RNA polymerase in a DE3 host drives very high-level expression of His-tagged protein for Ni-NTA purification.",
      features=[
        ("T7 terminator",26,72,"regulatory","Terminates T7 transcription after the insert."),
        ("MCS + His/thrombin/T7 tags",140,287,"tag","Expression cassette details: optional C-terminal 6xHis (140-157, only if the insert has no stop codon); multiple cloning site (158-203, NcoI ... XhoI; a/b/c versions cover three reading frames); T7 tag, the gene 10 leader peptide (207-239); thrombin cleavage site (240-262) to remove the N-terminal tags; N-terminal 6xHis (270-287) for Ni-NTA purification."),
        ("T7lac promoter",340,410,"promoter","T7 promoter with lac operator; needs T7 RNA polymerase from a DE3 lysogen, IPTG-inducible."),
        ("lacI",773,1852,"regulatory","Lac repressor; tightens control of the T7lac promoter and of T7 polymerase in the host."),
        ("pBR322 ori",3100,3800,"origin","Medium-copy origin (with rop/bom region)."),
        ("KanR",3995,4807,"selection","Kanamycin selection."),
        ("f1 origin",4903,5358,"origin","Single-stranded DNA production."),
      ],
      notes=["Clone in a non-DE3 strain (e.g. DH5alpha), express in BL21(DE3) or similar.",
             "Feature numbering follows the Novagen map, where the expression cassette sits at the start of the sequence."],
      sources=[("Addgene backbone data (pET-28a(+))","https://www.addgene.org/258844/")]),
 dict(slug="pgex-4t-1", name="pGEX-4T-1", size=4969, type="Bacterial GST fusion expression vector",
      host="E. coli", selection="Ampicillin", copy="High (ColE1-type ori)",
      summary="Expresses the insert as an N-terminal GST fusion for glutathione-affinity purification; the GST tag often improves solubility and can be cut off with thrombin.",
      features=[
        ("tac promoter",183,211,"promoter","Strong hybrid trp/lacUV5 promoter, IPTG-inducible."),
        ("lac operator",219,235,"regulatory","Lac repressor binding site."),
        ("GST",258,911,"tag","Glutathione S-transferase (26 kDa) from Schistosoma japonicum; affinity tag and solubility enhancer."),
        ("Thrombin site",918,935,"tag","Cleavage site between GST and the insert."),
        ("MCS",936,970,"cloning","Cloning site in three reading frames across the 4T-1/2/3 versions; stop codons in all frames downstream."),
        ("AmpR promoter + bla",1272,2237,"selection","Ampicillin selection."),
        ("ori",2408,2996,"origin","ColE1/pMB1-type high-copy origin."),
        ("lacIq + lacI",3240,4400,"regulatory","Overexpressed lac repressor for tight tac control."),
        ("CAP site + lac promoter",4413,4479,"promoter","Drives lacZ-alpha."),
        ("lacZ-alpha",4523,5050,"reporter","Alpha-peptide fragment (wraps around the origin of numbering)."),
      ],
      notes=["Purify on glutathione-Sepharose; cleave with thrombin if tag-free protein is needed.",
             "Check the reading frame: 4T-1, 4T-2 and 4T-3 differ by one base in the MCS."],
      sources=[("Addgene vector database","https://www.addgene.org/vector-database/2876/")]),
 dict(slug="pmal-c2x", name="pMAL-c2X", size=6645, type="Bacterial MBP fusion expression vector",
      host="E. coli", selection="Ampicillin", copy="High",
      summary="Expresses the insert fused to maltose-binding protein (MBP, ~42 kDa) in the cytoplasm, for amylose-affinity purification and improved solubility; factor Xa removes the tag.",
      features=[
        ("lacIq promoter + lacI",3,1163,"regulatory","Overexpressed lac repressor controlling the tac promoter."),
        ("tac promoter",1406,1434,"promoter","IPTG-inducible expression promoter."),
        ("lac operator",1442,1458,"regulatory","Lac repressor binding site."),
        ("malE (MBP)",1500,2700,"tag","Maltose-binding protein fusion tag; purify on amylose resin, elute with maltose."),
        ("Factor Xa site",2700,2725,"tag","Protease cleavage site between MBP and insert."),
        ("MCS",2725,2820,"cloning","Polylinker: XmnI, EcoRI, BamHI, XbaI, SalI, PstI, HindIII."),
        ("lacZ-alpha",2820,3100,"reporter","Alpha-peptide downstream of the polylinker."),
        ("bla (AmpR)",3600,4500,"selection","Ampicillin selection."),
        ("pBR322 ori",4700,5400,"origin","Plasmid origin of replication."),
        ("M13/f1 origin",5500,6100,"origin","Single-stranded DNA production."),
      ],
      notes=["c2X = cytoplasmic expression; the p2X sister vector exports the fusion to the periplasm via the malE signal sequence.",
             "MBP is large; plan factor Xa cleavage if the tag interferes with assays."],
      sources=[("NEB pMAL manual","http://teachline.ls.huji.ac.il/72682/Booklets/NEB_Maltose_II.pdf")]),
 dict(slug="pacyc184", name="pACYC184", size=4245, type="Low/medium-copy compatible cloning vector",
      host="E. coli", selection="Chloramphenicol + tetracycline", copy="~15/cell (p15A)",
      summary="p15A-origin vector that coexists with ColE1/pUC/pBR322 plasmids in the same cell - the classic second plasmid for co-expression and compatibility experiments.",
      features=[
        ("cat promoter",220,322,"promoter","Drives the chloramphenicol resistance gene."),
        ("p15A ori",848,1393,"origin","Medium-copy origin, compatible with ColE1-family plasmids."),
        ("tet promoter",1505,1533,"promoter","Drives tetracycline resistance."),
        ("TcR (tetA)",1581,2771,"selection","Tetracycline efflux protein."),
        ("CmR (cat)",3805,4470,"selection","Chloramphenicol acetyltransferase (wraps around the origin of numbering)."),
      ],
      notes=["GenBank X06403. Unique cloning sites include sites inside the resistance genes for insertional inactivation.",
             "Lower copy number is gentler for toxic inserts than pUC-type vectors."],
      sources=[("NEB pACYC184 map","https://www.neb.com/en/~/media/nebus/page%20images/tools%20and%20resources/interactive%20tools/dna%20sequences%20and%20maps/pacyc184_map.pdf"),
               ("SnapGene pACYC184","https://www.snapgene.com/plasmids/basic_cloning_vectors/pACYC184")]),
 dict(slug="pcdna3-1-plus", name="pcDNA3.1(+)", size=5428, type="Mammalian expression vector",
      host="Mammalian cells (propagate in E. coli)", selection="Ampicillin (E. coli) + neomycin/G418 (mammalian)", copy="High in E. coli",
      summary="Constitutive mammalian expression from the CMV promoter, with G418 selection for stable cell lines and an SV40 origin for episomal replication in T-antigen cells (COS).",
      features=[
        ("CMV enhancer/promoter",232,819,"promoter","Strong constitutive expression in most mammalian cell lines."),
        ("T7 promoter",863,882,"promoter","In vitro transcription / sequencing priming site."),
        ("MCS",895,1010,"cloning","Large multiple cloning site, forward (+) orientation."),
        ("BGH poly(A)",1028,1252,"regulatory","Bovine growth hormone polyadenylation/termination signal; mRNA stability."),
        ("f1 origin",1298,1726,"origin","Single-stranded DNA production."),
        ("SV40 promoter + ori",1731,2074,"origin","Drives NeoR; SV40 origin replicates episomally in large-T-antigen cells."),
        ("NeoR/KanR",2136,2930,"selection","Neomycin phosphotransferase; G418 selection in mammalian cells."),
        ("SV40 poly(A)",3104,3234,"regulatory","Polyadenylation signal for the NeoR cassette."),
        ("pMB1 (pUC) ori",3617,4287,"origin","High-copy propagation in E. coli."),
        ("bla (AmpR)",4432,5292,"selection","Ampicillin selection in E. coli."),
      ],
      notes=["Use G418 (Geneticin), not neomycin, for mammalian selection - neomycin is toxic to mammalian cells.",
             "Untagged vector; sister versions carry Zeocin or Hygromycin selection instead of Neo."],
      sources=[("Thermo Fisher pcDNA3.1(+)","https://www.thermofisher.com/order/catalog/product/es/en/V79020"),
               ("Thermo Fisher vector map","https://assets.thermofisher.com/TFS-Assets/vectors/pcDNA3.1plus_map.pdf")]),
 dict(slug="pegfp-n1", name="pEGFP-N1", size=4733, type="Mammalian fluorescent fusion vector",
      host="Mammalian cells (propagate in E. coli)", selection="Kanamycin (E. coli) + neomycin/G418 (mammalian)", copy="High in E. coli",
      summary="Fuses EGFP to the C-terminus of your protein for live-cell localisation and transfection-efficiency checks, under the CMV promoter.",
      features=[
        ("CMV promoter/enhancer",1,589,"promoter","Strong constitutive mammalian expression."),
        ("MCS",591,671,"cloning","Clone your gene here, in frame with EGFP and without a stop codon."),
        ("EGFP",679,1398,"reporter","Enhanced GFP (F64L/S65T, human codon-optimised); excitation 488 nm, emission 507 nm."),
        ("SV40 poly(A)",1430,1642,"regulatory","mRNA processing/termination signal."),
        ("f1 origin",1649,2104,"origin","Single-stranded DNA production."),
        ("SV40 promoter + ori",2237,2594,"origin","Drives NeoR; episomal replication in T-antigen cells."),
        ("KanR/NeoR",2629,3423,"selection","Kanamycin selection in E. coli, G418 selection in mammalian cells (one gene, two promoters)."),
        ("HSV TK poly(A)",3601,3870,"regulatory","Polyadenylation signal for the resistance cassette."),
        ("pUC ori",4008,4675,"origin","High-copy propagation in E. coli."),
      ],
      notes=["N1 = EGFP at the C-terminus of the insert; the C1 version puts EGFP at the N-terminus.",
             "GenBank U55762.1."],
      sources=[("Clontech pEGFP-N1 vector information (via Scribd)","https://www.scribd.com/document/648223185/undefined")]),
]

def arc_path(cx, cy, r, a0, a1):
    # angles in degrees, 0 = top, clockwise
    def pt(a):
        rad = math.radians(a - 90)
        return cx + r * math.cos(rad), cy + r * math.sin(rad)
    x0, y0 = pt(a0); x1, y1 = pt(a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M {x0:.1f} {y0:.1f} A {r} {r} 0 {large} 1 {x1:.1f} {y1:.1f}"

def make_svg(p):
    size, cx, cy, r = p["size"], 500, 450, 285
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="900" viewBox="0 0 1000 900" font-family="sans-serif">',
             '<rect width="1000" height="900" fill="white"/>',
             f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#333" stroke-width="3"/>']
    for bp in range(0, size - 250, 500):
        a = bp / size * 360
        rad = math.radians(a - 90)
        x0, y0 = cx + (r-12)*math.cos(rad), cy + (r-12)*math.sin(rad)
        x1, y1 = cx + (r+12)*math.cos(rad), cy + (r+12)*math.sin(rad)
        lx, ly = cx + (r-38)*math.cos(rad), cy + (r-38)*math.sin(rad)
        parts.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#999" stroke-width="1.5"/>')
        parts.append(f'<text x="{lx:.0f}" y="{ly:.0f}" font-size="15" fill="#666" text-anchor="middle" dominant-baseline="middle">{bp}</text>')
    feats = []
    for label, start, end, cat, _fn in p["features"]:
        a0 = (start % size) / size * 360
        span = max((end - start) / size * 360, 4)
        feats.append([label, a0, a0 + span, cat, (a0 + a0 + span) / 2 % 360, 0])
    order = sorted(range(len(feats)), key=lambda i: feats[i][4])
    prev_ang, prev_lane = None, 0
    for i in order:
        ang = feats[i][4]
        lane = 0
        if prev_ang is not None and ang - prev_ang < 16:
            lane = 1 - prev_lane
        feats[i][5] = lane
        prev_ang, prev_lane = ang, lane
    for label, a0, a1, cat, mid_ang, lane in feats:
        color = COLORS[cat]
        parts.append(f'<path d="{arc_path(cx, cy, r, a0, a1)}" fill="none" stroke="{color}" stroke-width="34" stroke-linecap="butt" opacity="0.88"/>')
        mid = math.radians(mid_ang - 90)
        label_r = r + 58 + lane * 52
        lx, ly = cx + label_r*math.cos(mid), cy + label_r*math.sin(mid)
        if lane:
            x0, y0 = cx + (r+20)*math.cos(mid), cy + (r+20)*math.sin(mid)
            x1, y1 = cx + (label_r-14)*math.cos(mid), cy + (label_r-14)*math.sin(mid)
            parts.append(f'<line x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="#888" stroke-width="1.5"/>')
        anchor = "middle"
        if math.cos(mid) > 0.35: anchor = "start"
        elif math.cos(mid) < -0.35: anchor = "end"
        parts.append(f'<text x="{lx:.0f}" y="{ly:.0f}" font-size="18" font-weight="600" fill="#111" text-anchor="{anchor}" dominant-baseline="middle">{html.escape(label)}</text>')
    parts.append(f'<text x="{cx}" y="{cy-22}" font-size="34" font-weight="700" text-anchor="middle" fill="#111">{html.escape(p["name"])}</text>')
    parts.append(f'<text x="{cx}" y="{cy+16}" font-size="21" text-anchor="middle" fill="#444">{size:,} bp</text>')
    parts.append(f'<text x="{cx}" y="{cy+48}" font-size="16" text-anchor="middle" fill="#777">schematic map</text>')
    parts.append('</svg>')
    return "\n".join(parts)

def feature_table(p):
    rows = ["| Feature | Position (bp, approx.) | Built-in function |", "| --- | --- | --- |"]
    for label, start, end, cat, fn in p["features"]:
        end_disp = end if end <= p["size"] else end - p["size"]
        rows.append(f"| **{label}** | {start}-{end_disp} | {fn} |")
    return "\n".join(rows)

for p in PLASMIDS:
    d = ROOT / "plasmids" / p["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "map.svg").write_text(make_svg(p))
    notes = "\n".join(f"- {n}" for n in p["notes"])
    sources = "\n".join(f"- [{t}]({u})" for t, u in p["sources"])
    page = f"""# {p['name']}

![{p['name']} plasmid map](map.svg)

*{p['summary']}*

| Property | Value |
| --- | --- |
| Size | {p['size']:,} bp |
| Type | {p['type']} |
| Host | {p['host']} |
| Selection | {p['selection']} |
| Copy number | {p['copy']} |

## Built-in features

{feature_table(p)}

## Notes

{notes}

## Sources

{sources}

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
"""
    (d / "README.md").write_text(page)

index_rows = "\n".join(
    f"| [{p['name']}](plasmids/{p['slug']}/) | {p['size']:,} bp | {p['type']} | {p['selection']} |"
    for p in PLASMIDS)
readme = f"""# Plasmids

A small atlas of classic laboratory plasmids, collected by Jimmy Huygen.
Each plasmid page starts with a large circular map showing all its built-in
features - origin of replication, selectable markers, promoters, cloning
sites, tags and reporters - followed by a feature table explaining what
each element does.

## The collection

| Plasmid | Size | Type | Selection |
| --- | --- | --- | --- |
{index_rows}

## How to read the maps

- The circle is the plasmid DNA; numbers around the ring are base-pair positions.
- Coloured arcs are built-in features, labelled with their name.
- Orange = selection marker, teal = origin of replication, yellow = promoter,
  purple = cloning site, blue = tag/cleavage site, green = reporter,
  pink = regulatory element.

Maps are schematic and educational: feature order and relative sizes follow
published vector maps, but positions are approximate. Always verify against
the actual sequence file before experimental use.
"""
(ROOT / "README.md").write_text(readme)
print("generated", len(PLASMIDS), "plasmid pages")
