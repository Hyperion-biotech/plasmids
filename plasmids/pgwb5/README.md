# pGWB5

![pGWB5 plasmid map](map.svg)

*Gateway binary vector for 35S-driven expression with a C-terminal sGFP
fusion - clone your gene by LR reaction and watch the protein glow in
plant cells, with kanamycin and hygromycin selection in planta.*

| Property | Value |
| --- | --- |
| Size | 17,992 bp (some sources give 17,961 bp for their sequence version) |
| Type | Binary Gateway destination vector (35S, C-terminal sGFP) |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli* DB3.1) |
| Selection | Kanamycin (bacteria) + kanamycin and hygromycin (plant) |
| Copy number | Low/medium (pBI/oriV backbone) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **nptII** | circa 1500-2300 | Plant kanamycin selection (NOS promoter). |
| **CaMV 35S promoter** | circa 3500-3900 | Strong constitutive promoter; drives the gene-sGFP fusion. |
| **Gateway cassette attR1-CmR-ccdB-attR2** | circa 3950-5700 | LR recombination replaces this cassette with your gene; keep the reading frame and omit the stop codon to fuse sGFP at the C-terminus. |
| **sGFP** | circa 5750-6500 | Synthetic GFP optimised for plant expression; fluorescent tag for localisation. |
| **NOS terminator** | circa 6600-6900 | Transcription termination after the fusion. |
| **HygR (hpt)** | circa 8500-9500 | Second plant selectable marker; hygromycin selection. |
| **KanR (bacterial)** | circa 12500-13300 | Kanamycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **oriV / trfA** | circa 15500-16800 | Broad-host-range replication in *Agrobacterium*. |

## Notes

- From the pGWB series of Nakagawa and colleagues (Shimane University);
  pGWB2 is the untagged 35S sister, pGWB5 adds the C-terminal sGFP,
  pGWB6 puts sGFP at the N-terminus.
- All pGWB vectors confer both kanamycin and hygromycin resistance in
  plants, which helps when one selection is leaky in your species.
- Empty vector carries ccdB: propagate in DB3.1; after LR, select on
  kanamycin (the manual suggests kanamycin + hygromycin in bacteria).
- At circa 18 kb it is the largest plasmid in this collection - expect
  lower transformation efficiency than the small pGreen vectors.

## Sources

- Nakagawa et al. (2007), *Bioscience, Biotechnology, and Biochemistry* 71:2095-2100; pGWB manual (Shimane University)
- [Novopro Labs - pGWB5 vector map and sequence](https://www.novoprolabs.com/vector/Vgeztoojs)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
