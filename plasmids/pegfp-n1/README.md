# pEGFP-N1

![pEGFP-N1 plasmid map](map.svg)

*Fuses EGFP to the C-terminus of your protein for live-cell localisation and transfection-efficiency checks, under the CMV promoter.*

| Property | Value |
| --- | --- |
| Size | 4,733 bp |
| Type | Mammalian fluorescent fusion vector |
| Host | Mammalian cells (propagate in E. coli) |
| Selection | Kanamycin (E. coli) + neomycin/G418 (mammalian) |
| Copy number | High in E. coli |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **CMV promoter/enhancer** | 1-589 | Strong constitutive mammalian expression. |
| **MCS** | 591-671 | Clone your gene here, in frame with EGFP and without a stop codon. |
| **EGFP** | 679-1398 | Enhanced GFP (F64L/S65T, human codon-optimised); excitation 488 nm, emission 507 nm. |
| **SV40 poly(A)** | 1430-1642 | mRNA processing/termination signal. |
| **f1 origin** | 1649-2104 | Single-stranded DNA production. |
| **SV40 promoter + ori** | 2237-2594 | Drives NeoR; episomal replication in T-antigen cells. |
| **KanR/NeoR** | 2629-3423 | Kanamycin selection in E. coli, G418 selection in mammalian cells (one gene, two promoters). |
| **HSV TK poly(A)** | 3601-3870 | Polyadenylation signal for the resistance cassette. |
| **pUC ori** | 4008-4675 | High-copy propagation in E. coli. |

## Notes

- N1 = EGFP at the C-terminus of the insert; the C1 version puts EGFP at the N-terminus.
- GenBank U55762.1.

## Sources

- [Clontech pEGFP-N1 vector information (via Scribd)](https://www.scribd.com/document/648223185/undefined)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
