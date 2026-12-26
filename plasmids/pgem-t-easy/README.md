# pGEM-T Easy

![pGEM-T Easy plasmid map](map.svg)

*Linearised vector with single 3'-T overhangs for direct cloning of PCR products made with Taq-type polymerases (TA cloning), with blue/white screening.*

| Property | Value |
| --- | --- |
| Size | 3,015 bp |
| Type | TA cloning vector for PCR products |
| Host | E. coli |
| Selection | Ampicillin |
| Copy number | High |

## Built-in features

| Feature | Position (bp, approx.) | Built-in function |
| --- | --- | --- |
| **lac promoter/operator** | 210-264 | Controls lacZ-alpha expression for blue/white screening. |
| **lacZ-alpha** | 284-667 | Alpha-peptide; insertional inactivation gives white colonies on X-gal/IPTG. |
| **SP6 promoter** | 306-324 | In vitro transcription from one strand. |
| **MCS + 3'-T overhangs** | 336-454 | Insertion site for PCR products; flanked by EcoRI, BstZI and NotI sites for insert release. |
| **T7 promoter** | 462-480 | In vitro transcription from the opposite strand. |
| **f1 origin** | 644-1099 | Single-stranded DNA production with helper phage. |
| **bla (AmpR)** | 1282-2142 | Ampicillin selection (with its promoter at 1177-1281). |
| **pUC-type ori** | 2200-2900 | High-copy plasmid origin. |

## Notes

- Supplied linearised (EcoRV cut + T added); the EcoRV site is not recovered after insert ligation.
- Works best with PCR products carrying 3'-A overhangs; proofreading polymerases need an A-tailing step first.

## Sources

- [Promega pGEM-T Easy manual (protocols.io)](https://www.protocols.io/view/pcr-cloning-with-blue-white-selection-and-easy-ins-t89erz6.html)

---
*Schematic educational map: feature order and relative sizes follow published maps, positions are approximate. Always verify against the actual sequence file before experimental use.*
