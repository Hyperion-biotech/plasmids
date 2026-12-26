# pET-28a(+)

![pET-28a(+) plasmid map](map.svg)

*Workhorse T7 expression vector: IPTG-induced T7 RNA polymerase in a DE3 host drives very high-level expression of His-tagged protein for Ni-NTA purification.*

| Property | Value |
| --- | --- |
| Size | 5,369 bp |
| Type | Bacterial protein expression vector |
| Host | E. coli BL21(DE3) for expression |
| Selection | Kanamycin |
| Copy number | Medium (pBR322 ori) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **T7 terminator** | 26-72 | Terminates T7 transcription after the insert. |
| **MCS + His/thrombin/T7 tags** | 140-287 | Expression cassette details: optional C-terminal 6xHis (140-157, only if the insert has no stop codon); multiple cloning site (158-203, NcoI ... XhoI; a/b/c versions cover three reading frames); T7 tag, the gene 10 leader peptide (207-239); thrombin cleavage site (240-262) to remove the N-terminal tags; N-terminal 6xHis (270-287) for Ni-NTA purification. |
| **T7lac promoter** | 340-410 | T7 promoter with lac operator; needs T7 RNA polymerase from a DE3 lysogen, IPTG-inducible. |
| **lacI** | 773-1852 | Lac repressor; tightens control of the T7lac promoter and of T7 polymerase in the host. |
| **pBR322 ori** | 3100-3800 | Medium-copy origin (with rop/bom region). |
| **KanR** | 3995-4807 | Kanamycin selection. |
| **f1 origin** | 4903-5358 | Single-stranded DNA production. |

## Notes

- Clone in a non-DE3 strain (e.g. DH5alpha), express in BL21(DE3) or similar.
- Feature numbering follows the Novagen map, where the expression cassette sits at the start of the sequence.

## Sources

- [Addgene backbone data (pET-28a(+))](https://www.addgene.org/258844/)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
