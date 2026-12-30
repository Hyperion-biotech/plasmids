# pBIN61-p19

![pBIN61-p19 plasmid map](map.svg)

*The classic silencing-suppressor helper: a binary vector expressing the
tomato bushy stunt virus (TBSV) p19 protein from the CaMV 35S promoter.
Co-infiltrate it next to your construct of interest to boost transient
expression.*

| Property | Value |
| --- | --- |
| Size | circa 13.2 kb (exact length not verified from a full sequence; see Notes) |
| Type | Binary helper vector, 35S::p19 silencing suppressor |
| Host | Plants via *Agrobacterium tumefaciens* (propagate in *E. coli*) |
| Selection | Kanamycin (bacteria) + kanamycin via nos-nptII (plant) |
| Copy number | Low/medium in *E. coli* and *Agrobacterium* (RK2/pBIN19-derived backbone) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **CaMV 35S promoter** | circa 300-1100 | Strong constitutive promoter driving p19 in plant cells. |
| **p19 (TBSV ORF4)** | circa 1150-1700 | 19 kDa viral suppressor of post-transcriptional gene silencing. p19 binds 21-nt siRNA duplexes as a dimer, sequestering them so they cannot be loaded into RISC; the transgene mRNA of a co-infiltrated construct is therefore degraded much less and protein accumulates to higher levels. |
| **35S terminator** | circa 1750-2200 | CaMV 35S transcription terminator behind the p19 cassette. |
| **nos-nptII** | circa 2600-4300 | Nopaline synthase promoter driving neomycin phosphotransferase II; kanamycin selection of transformed plant tissue (only needed for stable transformation). |
| **KanR (bacterial)** | circa 6000-6900 | Kanamycin resistance for selection in *E. coli* and *Agrobacterium*. |
| **RK2 oriV / backbone** | circa 7600-10800 | pBIN19-derived binary backbone: broad-host-range replication and maintenance in *Agrobacterium*. |
| **T-DNA borders (LB/RB)** | flanking the 35S::p19 + nos-nptII cassettes | Delimit the DNA segment transferred into the plant genome. |

## Notes

- Described by Voinnet, Rivas, Mestre & Baulcombe (2003), who showed that
  co-infiltration of 35S::p19 strongly enhances transient expression in
  *Nicotiana benthamiana* by suppressing gene silencing. The construct is
  usually obtained as a gift from the Baulcombe lab rather than from a
  catalogue; pJL89 (Lindbo) is sometimes confused with it, but pJL89 is an
  empty binary vector for viral cDNA clones and does **not** carry p19.
- **Use in co-infiltration:** grow the p19 strain separately and mix it
  with the construct strain before infiltration. In the
  [standard protocol](../../protocols/agrobacterium-35s-transient-expression.md)
  the p19 culture is used at **OD600 0.1-0.2** alongside the construct at
  OD600 0.2-0.4 (keep the total at or below about 1.0). Some published
  assays use much less p19 (down to OD600 0.05 or a 1:50 mix) when only a
  mild boost is wanted, or more when maximum accumulation matters - titrate
  for your readout, because strong silencing suppression can itself affect
  phenotypes.
- **Size honesty:** no complete annotated sequence of pBIN61-p19 was found
  in Addgene or a public sequence file. A published EcoRI/HindIII digest
  gives fragments of about 11.7 kb + 764 + 411 + 290 bp, i.e. circa
  13.2 kb in total; that estimate is used here and feature positions are
  schematic.
- p19 is a helper, not an expression vector for your gene: clone your
  construct in a separate binary vector (for example
  [pGreenII 0029 62-SK](../pgreenii-0029-62-sk/) or
  [pCAMBIA1302](../pcambia1302/)) and deliver both T-DNAs by mixing the
  two *Agrobacterium* cultures.

## Sources

- Voinnet, Rivas, Mestre & Baulcombe (2003), *Plant Journal* 33:949-956 -
  enhanced transient expression based on suppression of gene silencing by
  TBSV p19
- Ye, Malinina & Patel (2003), *Nature* 426:874-878 - p19 binds and
  sequesters 21-nt siRNA duplexes
- Bendahmane et al. (2002), *Plant Journal* 32:195-204 - pBIN61 backbone
  (35S cassette in pBIN19, nos-nptII plant selection)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
