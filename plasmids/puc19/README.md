# pUC19

![pUC19 plasmid map](map.svg)

*Small, very high-copy cloning vector for propagating and sequencing DNA inserts, with blue/white screening. Not an expression vector.*

| Property | Value |
| --- | --- |
| Size | 2,686 bp |
| Type | High-copy cloning vector |
| Host | E. coli |
| Selection | Ampicillin |
| Copy number | High (500-700/cell) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **lac promoter/operator** | 110-190 | Drives lacZ-alpha expression; IPTG-inducible in lacIq hosts. |
| **lacZ-alpha + MCS** | 190-470 | Alpha-peptide of beta-galactosidase with the multiple cloning site inside it; insertion disrupts alpha-complementation (blue/white screening on X-gal/IPTG). MCS sites include EcoRI, SacI, KpnI, SmaI, BamHI, XbaI, SalI, PstI, HindIII. |
| **pMB1 ori (mutated)** | 800-1450 | pMB1 origin without rop and with a copy-up mutation: very high copy number. |
| **bla (AmpR)** | 1600-2500 | Beta-lactamase; ampicillin selection. |

## Notes

- Differs from pUC18 only in the orientation of the MCS.
- Needs a host with lacZ-delta-M15 (e.g. DH5alpha, JM109) for blue/white screening.

## Sources

- [Thermo Fisher - pUC19](https://www.thermofisher.com/order/catalog/product/SD0061)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
