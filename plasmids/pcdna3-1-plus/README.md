# pcDNA3.1(+)

![pcDNA3.1(+) plasmid map](map.svg)

*Constitutive mammalian expression from the CMV promoter, with G418 selection for stable cell lines and an SV40 origin for episomal replication in T-antigen cells (COS).*

| Property | Value |
| --- | --- |
| Size | 5,428 bp |
| Type | Mammalian expression vector |
| Host | Mammalian cells (propagate in E. coli) |
| Selection | Ampicillin (E. coli) + neomycin/G418 (mammalian) |
| Copy number | High in E. coli |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **CMV enhancer/promoter** | 232-819 | Strong constitutive expression in most mammalian cell lines. |
| **T7 promoter** | 863-882 | In vitro transcription / sequencing priming site. |
| **MCS** | 895-1010 | Large multiple cloning site, forward (+) orientation. |
| **BGH poly(A)** | 1028-1252 | Bovine growth hormone polyadenylation/termination signal; mRNA stability. |
| **f1 origin** | 1298-1726 | Single-stranded DNA production. |
| **SV40 promoter + ori** | 1731-2074 | Drives NeoR; SV40 origin replicates episomally in large-T-antigen cells. |
| **NeoR/KanR** | 2136-2930 | Neomycin phosphotransferase; G418 selection in mammalian cells. |
| **SV40 poly(A)** | 3104-3234 | Polyadenylation signal for the NeoR cassette. |
| **pMB1 (pUC) ori** | 3617-4287 | High-copy propagation in E. coli. |
| **bla (AmpR)** | 4432-5292 | Ampicillin selection in E. coli. |

## Notes

- Use G418 (Geneticin), not neomycin, for mammalian selection - neomycin is toxic to mammalian cells.
- Untagged vector; sister versions carry Zeocin or Hygromycin selection instead of Neo.

## Sources

- [Thermo Fisher pcDNA3.1(+)](https://www.thermofisher.com/order/catalog/product/es/en/V79020)
- [Thermo Fisher vector map](https://assets.thermofisher.com/TFS-Assets/vectors/pcDNA3.1plus_map.pdf)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
