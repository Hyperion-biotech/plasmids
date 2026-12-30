# pGreenII 0029 62-SK

![pGreenII 0029 62-SK plasmid map](map.svg)

*Small, high-copy binary vector for 35S-driven overexpression, famous for
transient assays in Nicotiana benthamiana. It only replicates in
Agrobacterium when the helper plasmid pSoup is present in the same cell.*

| Property | Value |
| --- | --- |
| Size | circa 4.6 kb (exact length depends on the sequence version; GenBank EU048865) |
| Type | Binary plant overexpression vector (35S::MCS) |
| Host | Plants via *Agrobacterium tumefaciens* + pSoup (propagate in *E. coli*) |
| Selection | Kanamycin (bacteria) + kanamycin via nos-nptII (plant) |
| Copy number | High in *E. coli*; pSa origin in *Agrobacterium* (needs pSoup) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **CaMV 35S promoter** | circa 200-550 | Strong constitutive promoter; drives your cloned gene in plant cells. |
| **MCS (pBluescript)** | circa 580-760 | Multiple cloning site derived from pBluescript; insert your gene of interest here. |
| **CaMV terminator** | circa 780-1100 | Transcription termination / polyadenylation signal after the MCS. |
| **nos-nptII** | circa 1400-2300 | Plant selectable marker (NOS promoter); kanamycin selection of transformants. This cassette is what the "0029" in the name stands for. |
| **KanR (bacterial)** | circa 2600-3400 | Kanamycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **pSa origin** | circa 3700-4300 | Origin of replication for *Agrobacterium*; the RepA replicase is supplied in trans by the helper plasmid pSoup (tetracycline-resistant), so pGreen stays small. |

## Notes

- From the pGreen series of Hellens et al. (2000); the 62-SK T-DNA with the
  35S-MCS cassette is described in Hellens et al. (2005), the standard
  reference for transient expression vectors.
- Without pSoup in the same *Agrobacterium* strain, this plasmid is lost -
  always check both plasmids are present (kanamycin + tetracycline).
- Its small size and high copy number in *E. coli* make cloning fast;
  a favourite effector vector in dual-luciferase and co-expression assays.
- Exact size: published sequence versions differ slightly, so this page
  gives circa 4.6 kb rather than a false exact number.

## Sources

- Hellens et al. (2000), *Plant Molecular Biology* 42:819-832 (pGreen series)
- Hellens et al. (2005), *Plant Methods* 1:13 (transient expression vectors, incl. 0029 62-SK)
- [Wikipedia - pGreen](https://en.wikipedia.org/wiki/PGreen)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
