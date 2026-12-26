# pGEX-4T-1

![pGEX-4T-1 plasmid map](map.svg)

*Expresses the insert as an N-terminal GST fusion for glutathione-affinity purification; the GST tag often improves solubility and can be cut off with thrombin.*

| Property | Value |
| --- | --- |
| Size | 4,969 bp |
| Type | Bacterial GST fusion expression vector |
| Host | E. coli |
| Selection | Ampicillin |
| Copy number | High (ColE1-type ori) |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **tac promoter** | 183-211 | Strong hybrid trp/lacUV5 promoter, IPTG-inducible. |
| **lac operator** | 219-235 | Lac repressor binding site. |
| **GST** | 258-911 | Glutathione S-transferase (26 kDa) from Schistosoma japonicum; affinity tag and solubility enhancer. |
| **Thrombin site** | 918-935 | Cleavage site between GST and the insert. |
| **MCS** | 936-970 | Cloning site in three reading frames across the 4T-1/2/3 versions; stop codons in all frames downstream. |
| **AmpR promoter + bla** | 1272-2237 | Ampicillin selection. |
| **ori** | 2408-2996 | ColE1/pMB1-type high-copy origin. |
| **lacIq + lacI** | 3240-4400 | Overexpressed lac repressor for tight tac control. |
| **CAP site + lac promoter** | 4413-4479 | Drives lacZ-alpha. |
| **lacZ-alpha** | 4523-81 | Alpha-peptide fragment (wraps around the origin of numbering). |

## Notes

- Purify on glutathione-Sepharose; cleave with thrombin if tag-free protein is needed.
- Check the reading frame: 4T-1, 4T-2 and 4T-3 differ by one base in the MCS.

## Sources

- [Addgene vector database](https://www.addgene.org/vector-database/2876/)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
