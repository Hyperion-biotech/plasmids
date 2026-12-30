# pEarleyGate100

![pEarleyGate100 plasmid map](map.svg)

*Gateway destination vector for untagged 35S-driven overexpression in
plants: one LR reaction moves your gene from an entry clone into the T-DNA,
with Basta selection in planta.*

| Property | Value |
| --- | --- |
| Size | 11,650 bp (some sequence files differ by 1-2 bp) |
| Type | Binary Gateway destination vector (35S, no tag) |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli* DB3.1) |
| Selection | Kanamycin (bacteria) + Basta/phosphinothricin via bar (plant) |
| Copy number | High in *E. coli* |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **bar (BlpR)** | 376-924 | Phosphinothricin acetyltransferase under the MAS promoter; Basta herbicide selection of transgenic plants. |
| **CaMV 35S promoter** | 2306-2651 | Strong constitutive promoter with upstream enhancer; drives the cloned gene. |
| **Gateway cassette attR1-CmR-ccdB-attR2** | 2663-4367 | LR recombination replaces this cassette (chloramphenicol resistance + ccdB killer gene) with your gene of interest from an entry clone. |
| **OCS terminator** | 4420-5127 | Octopine synthase 3' sequences; transcription termination after the insert. |
| **KanR (bacterial)** | circa 6696-7500 | Kanamycin resistance in the backbone, for selection in *E. coli* and *Agrobacterium*. |
| **pVS1 origin** | circa 9000-10000 | Replication in *Agrobacterium* (pCAMBIA-derived backbone). |

## Notes

- From Earley et al. (2006), the pEarleyGate series; the 100-series member
  without any epitope or fluorescent tag. Tagged sisters (HA, FLAG, cMyc,
  YFP/GFP/CFP) share the same backbone.
- The empty destination vector carries ccdB, so propagate it in a
  ccdB-resistant *E. coli* strain such as DB3.1; after the LR reaction,
  select on kanamycin.
- No tag means the protein is expressed in its native form - good when a
  tag might disturb function or localisation.

## Sources

- Earley et al. (2006), *The Plant Journal* 45:616-629
- [Novopro Labs - pEarleyGate 100 vector map and sequence](https://www.novoprolabs.com/vector/V10866)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
