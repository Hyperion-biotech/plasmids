# pGA3780

![pGA3780 plasmid map](map.svg)

*Rice binary vector with the rice Actin1 (Act1) promoter for mild,
constitutive expression in monocots - the actin counterpart to the strong
maize ubiquitin vectors of the same pGA series.*

| Property | Value |
| --- | --- |
| Size | circa 13 kb (exact length not verified; see Notes) |
| Type | Binary plant transformation / expression vector, rice Act1 promoter::MCS |
| Host | Rice and other monocots via *Agrobacterium tumefaciens* (propagate in *E. coli*) |
| Selection | Tetracycline (bacteria, pGA1611 parent backbone) + hygromycin via 35S-hph (plant) |
| Copy number | Low/medium (RK2-type oriV backbone of the pGA series) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **Rice Act1 promoter + 5' intron** | circa 200-1700 | Promoter of the rice *Actin1* gene including its 5' non-coding exon and first intron. The intron is essential for full activity (intron-mediated enhancement). Constitutive and strong in rice and other cereals, where CaMV 35S is comparatively weak and uneven. |
| **MCS** | circa 1750-1950 | Multiple cloning site for the gene of interest, between the Act1 promoter and the nos terminator. |
| **nos terminator** | circa 2000-2300 | Nopaline synthase transcription terminator. |
| **35S-hph (HygR)** | circa 2800-4800 | Hygromycin phosphotransferase driven by CaMV 35S; hygromycin selection of transformed rice callus/plants. |
| **TetR (bacterial)** | circa 6500-7700 | Tetracycline resistance of the pGA1611-derived backbone for selection in *E. coli* and *Agrobacterium* (verify against your copy, see Notes). |
| **oriV / backbone** | circa 8300-11600 | Broad-host-range replication and maintenance in *Agrobacterium*. |
| **T-DNA borders (LB/RB)** | flanking the Act1::MCS + 35S-hph cassettes | Delimit the DNA segment transferred into the plant genome. |

## Notes

- From the pGA rice vector series (Kim et al., 2009), built by modifying
  pGA1611: the maize ubiquitin promoter cassette of the parent was
  replaced by the rice Act1 promoter, deliberately giving **milder**
  expression than the ubiquitin-driven pGA3426/pGA3436 overexpression
  vectors. Choose pGA3780 when strong overexpression is a problem (toxic
  products, developmental phenotypes) or when a more native expression
  level in rice is wanted.
- The rice Act1 promoter itself (McElroy et al., 1990) needs its 5' intron
  for high-level expression; the roughly 1.3 kb upstream region plus the
  leader intron contains the elements for strong constitutive expression
  in transformed rice. Actin promoters are a standard 35S alternative in
  monocots, where 35S activity is often lower and more tissue-dependent
  than in dicots.
- **Size/selection honesty:** no complete annotated sequence of pGA3780
  was found, so the exact length is not stated. The sequenced parent
  pGA1611 is 13,476 bp with tetracycline selection in bacteria and
  hygromycin (35S-hph) in plants; pGA3780 is the same backbone with the
  promoter cassette swapped, hence "circa 13 kb" and the parent-derived
  selection listed above. Verify both against the sequence or supplier
  data of your own copy before experimental use.

## Sources

- Kim et al. (2009), *Journal of Plant Biology* 52 - cloning vectors for
  rice; pGA3780 = rice Actin1 promoter, mild expression, derived from
  pGA1611
- McElroy, Zhang, Cao & Wu (1990), *Plant Cell* 2:163-171 - rice Act1
  promoter and 5' intron requirement
- [Novopro Labs - pGA1611 vector map and sequence](https://www.novoprolabs.com/vector/Vgy2dioa)
  (parent backbone: 13,476 bp, tetracycline, oriV, 35S-hph)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
