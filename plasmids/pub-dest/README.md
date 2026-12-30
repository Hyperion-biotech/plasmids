# pUB-DEST

![pUB-DEST plasmid map](map.svg)

*Gateway destination vector driven by the Arabidopsis UBQ10 promoter
instead of CaMV 35S: moderate, prolonged and more temporally stable
expression for fluorescent tagging in transient and stable assays.*

| Property | Value |
| --- | --- |
| Size | 10,818 bp (annotated sequence file; see Notes) |
| Type | Binary Gateway destination vector, UBQ10 promoter, no fluorescent tag (tag versions exist) |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli*, ccdB-resistant strain) |
| Selection | Spectinomycin (bacteria) + Basta / phosphinothricin via BarR (plant) |
| Copy number | pBR322 origin in *E. coli*, pVS1 replicon in *Agrobacterium* |

## Built-in features

| Feature | Position (bp) | Built-in function |
| --- | --- | --- |
| **pUBQ10 promoter** | 1-639 | Arabidopsis *UBIQUITIN10* (AT4G05320) promoter. Constitutive in most tissues; expression is generally more moderate than 35S but stays elevated much longer after transient transformation and is less prone to the patchy silencing often seen with 35S in stable lines. |
| **Gateway attR1 / CmR / ccdB / attR2** | 668-2372 | LR recombination cassette: your entry-clone insert replaces CmR-ccdB. Propagate the empty destination vector only in a ccdB-resistant *E. coli* strain (e.g. DB3.1). |
| **T35S terminator** | 2449-2657 | CaMV 35S terminator behind the Gateway cassette. |
| **BarR** | 2707-3857 | Phosphinothricin acetyltransferase; Basta selection of transformed plant tissue. |
| **SpecR** | 4257-5267 | Spectinomycin/streptomycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **pBR322 ori** | 5718-6398 | Origin of replication in *E. coli*. |
| **pVS1 replicon** | 6808-9401 | Replication and stability functions for maintenance in *Agrobacterium*. |
| **T-DNA borders (LB/RB)** | RB 10378-10526, LB flanking the expression + BarR cassettes | Delimit the DNA segment transferred into the plant genome. |

## Notes

- From the Grefen et al. (2010) UBQ10 vector set. The same backbone exists
  with N- or C-terminal fluorescent tags (pUBN-GFP-DEST, pUBC-GFP-DEST and
  many colour variants), so a tagged and an untagged version of the same
  construct can be compared under identical regulation.
- Grefen et al. showed that, unlike the 35S-driven equivalent, expression
  from pUBQ10 remained elevated for more than two weeks after transient
  transformation of tobacco and Arabidopsis tissue, at levels comparable to
  a native promoter in their test case - useful when 35S overexpression
  mislocalises a protein or silences in stable lines. Other studies note
  UBQ10 can be weaker than 35S in tobacco transient assays, so "more
  stable" does not automatically mean "stronger" everywhere.
- **Size honesty:** the annotated sequence file of pUB-DEST is 10,818 bp.
  Addgene entries for constructs in this backbone list the backbone
  "without insert" as 9,210 bp (i.e. after the Gateway cassette is
  replaced); both numbers are correct for different states of the plasmid.

## Sources

- Grefen, Donald, Hashimoto, Kudla, Schumacher & Blatt (2010),
  *Plant Journal* 64:355-365 - UBQ10 promoter vector set, prolonged
  expression versus 35S
- [pUB-DEST annotated sequence (Ruhr-Universität Bochum)](https://www.botanik.ruhr-uni-bochum.de/mcb/mam/Resources/gb/pub-dest.gb)
- [Addgene #84733 - pUB-cSypHer in the pUB-DEST backbone](https://www.addgene.org/84733/)
  (spectinomycin in bacteria, Basta in plants)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
