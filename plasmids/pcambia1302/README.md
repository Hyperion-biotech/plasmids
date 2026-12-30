# pCAMBIA1302

![pCAMBIA1302 plasmid map](map.svg)

*Compact CAMBIA binary vector with an enhanced (double-enhancer) CaMV 35S
promoter, an MCS in front of the mgfp5 fluorescent reporter, and hygromycin
selection in plants.*

| Property | Value |
| --- | --- |
| Size | 10,549 bp |
| Type | Binary plant transformation / expression vector (35S::MCS-mgfp5) |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli*) |
| Selection | Kanamycin (bacteria) + hygromycin B (plant) |
| Copy number | High in *E. coli* (ColE1), stable in *Agrobacterium* (pVS1) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **mgfp5 + 6xHis** | 17-751 | Modified GFP with folding-enhancement mutations and the cryptic intron removed, so it fluoresces reliably in plant tissue; clone in frame in the MCS for a C-terminal GFP fusion. |
| **pVS1 StaA / RepA** | 2381-4512 | Stability and replication functions of the pVS1 replicon for maintenance in *Agrobacterium*. |
| **KanR (bacterial)** | 6117-6911 | Kanamycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **HygR (hpt)** | 7652-8677 | Hygromycin B phosphotransferase; hygromycin selection of transformed plant tissue. |
| **CaMV 35S promoter (enhanced)** | 8745-9422 | 35S promoter with duplicated enhancer region; strong constitutive expression in plants. |
| **T-DNA borders (LB/RB)** | flanking the expression + hygromycin cassettes | Delimit the DNA segment transferred into the plant genome. |

## Notes

- From the CAMBIA (Canberra) pCAMBIA series; GenBank AF234298.
- The enhanced 35S promoter is stronger than the single-enhancer version
  used in pBI121.
- Empty vector already fluoresces (35S-driven mgfp5), which makes it a
  handy positive control for agro-infiltration - see the
  [standard protocol](../../protocols/agrobacterium-35s-transient-expression.md).

## Sources

- [SnapGene - pCAMBIA1302 sequence and map](https://www.snapgene.com/plasmids/plant_vectors/pCAMBIA1302)
- [Novopro Labs - pCAMBIA1302 vector map and sequence](https://www.novoprolabs.com/vector/V10892)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
