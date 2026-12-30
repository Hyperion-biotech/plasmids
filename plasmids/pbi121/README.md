# pBI121

![pBI121 plasmid map](map.svg)

*The classic binary vector for Agrobacterium-mediated plant transformation:
the CaMV 35S promoter drives the GUS reporter inside the T-DNA, so
transformed tissue turns blue in a histochemical GUS assay.*

| Property | Value |
| --- | --- |
| Size | 14,758 bp |
| Type | Binary plant transformation vector (35S::GUS) |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli*) |
| Selection | Kanamycin (bacteria) + kanamycin via nptII (plant) |
| Copy number | Low/medium (pRK2/oriV replicon) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **nptII (NeoR/KanR)** | 2838-3632 | Plant selectable marker under the NOS promoter; kanamycin selection of transformants. |
| **CaMV 35S promoter** | 5461-5806 | Strong constitutive promoter from cauliflower mosaic virus; drives GUS in plant cells. |
| **GUS (uidA)** | 5845-7656 | Beta-glucuronidase reporter; X-Gluc substrate gives a blue precipitate in expressing tissue. Followed by a NOS terminator. |
| **trfA** | 10242-11390 | Replication protein for the broad-host-range oriV; lets the plasmid replicate in *Agrobacterium*. |
| **KanR (bacterial)** | 11689-12483 | Kanamycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **oriV** | 14065-18 | pRK2 origin of replication (broad host range). |
| **T-DNA borders (LB/RB)** | flanking the 35S::GUS + nptII cassettes | Delimit the DNA segment transferred into the plant genome. |

## Notes

- Derived from pBin19 (Bevan, 1984); the 35S::GUS cassette was added by
  Jefferson and colleagues (1987).
- The MCS in front of GUS (sites include HindIII, BamHI, EcoRI) is often
  used to replace GUS with a gene of interest, keeping 35S-driven expression.
- Because the plant marker is also kanamycin, bacterial and plant selection
  use the same antibiotic - convenient, but check escapes carefully.

## Sources

- [Addgene vector database - pBI121](https://www.addgene.org/vector-database/1913/)
- [SnapGene - pBI121 sequence and map](https://www.snapgene.com/plasmids/plant_vectors/pBI121)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
