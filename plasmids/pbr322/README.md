# pBR322

![pBR322 plasmid map](map.svg)

*One of the first widely used E. coli cloning vectors (Bolivar & Rodriguez, 1977). Two selectable markers with unique restriction sites inside them allow insertional inactivation screening.*

| Property | Value |
| --- | --- |
| Size | 4,361 bp |
| Type | Cloning vector (classic) |
| Host | E. coli |
| Selection | Ampicillin + tetracycline |
| Copy number | Medium (~15-20/cell) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **tetA (TcR)** | 86-1276 | Tetracycline efflux pump; confers tetracycline resistance. BamHI/SalI sites inside allow insertional inactivation. |
| **rop** | 1915-2106 | Rop protein restrains replication, keeping copy number moderate. |
| **pMB1 ori** | 2534-3122 | ColE1/pMB1-type origin of replication. |
| **bla (AmpR)** | 3293-4153 | TEM-1 beta-lactamase; confers ampicillin resistance. PstI site inside allows insertional inactivation. |

## Notes

- Over 40 unique restriction sites; no MCS/polylinker and no blue/white screening - screening is by insertional inactivation and replica plating.
- Ancestor of many later vectors: its bla gene and pMB1 origin live on in pUC, pET and many other backbones.

## Sources

- [Wikipedia - pBR322](https://en.wikipedia.org/wiki/PBR322)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
