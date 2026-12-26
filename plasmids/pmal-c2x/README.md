# pMAL-c2X

![pMAL-c2X plasmid map](map.svg)

*Expresses the insert fused to maltose-binding protein (MBP, ~42 kDa) in the cytoplasm, for amylose-affinity purification and improved solubility; factor Xa removes the tag.*

| Property | Value |
| --- | --- |
| Size | 6,645 bp |
| Type | Bacterial MBP fusion expression vector |
| Host | E. coli |
| Selection | Ampicillin |
| Copy number | High |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **lacIq promoter + lacI** | 3-1163 | Overexpressed lac repressor controlling the tac promoter. |
| **tac promoter** | 1406-1434 | IPTG-inducible expression promoter. |
| **lac operator** | 1442-1458 | Lac repressor binding site. |
| **malE (MBP)** | 1500-2700 | Maltose-binding protein fusion tag; purify on amylose resin, elute with maltose. |
| **Factor Xa site** | 2700-2725 | Protease cleavage site between MBP and insert. |
| **MCS** | 2725-2820 | Polylinker: XmnI, EcoRI, BamHI, XbaI, SalI, PstI, HindIII. |
| **lacZ-alpha** | 2820-3100 | Alpha-peptide downstream of the polylinker. |
| **bla (AmpR)** | 3600-4500 | Ampicillin selection. |
| **pBR322 ori** | 4700-5400 | Plasmid origin of replication. |
| **M13/f1 origin** | 5500-6100 | Single-stranded DNA production. |

## Notes

- c2X = cytoplasmic expression; the p2X sister vector exports the fusion to the periplasm via the malE signal sequence.
- MBP is large; plan factor Xa cleavage if the tag interferes with assays.

## Sources

- [NEB pMAL manual](http://teachline.ls.huji.ac.il/72682/Booklets/NEB_Maltose_II.pdf)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
