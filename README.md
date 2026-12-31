![DNA helix with plasmid rings and qPCR curves](assets/banner.webp)

# Plasmids

A small atlas of classic laboratory plasmids.
Each plasmid page starts with a large circular map showing all its built-in
features - origin of replication, selectable markers, promoters, cloning
sites, tags and reporters - followed by a feature table explaining what
each element does.

## The collection

| Plasmid | Size | Type | Selection |
| --- | --- | --- | --- |
| [pBR322](plasmids/pbr322/) | 4,361 bp | Cloning vector (classic) | Ampicillin + tetracycline |
| [pUC19](plasmids/puc19/) | 2,686 bp | High-copy cloning vector | Ampicillin |
| [pBluescript II SK(+)](plasmids/pbluescript-ii-sk-plus/) | 2,961 bp | Phagemid cloning / sequencing vector | Ampicillin |
| [pGEM-T Easy](plasmids/pgem-t-easy/) | 3,015 bp | TA cloning vector for PCR products | Ampicillin |
| [pET-28a(+)](plasmids/pet-28a-plus/) | 5,369 bp | Bacterial protein expression vector | Kanamycin |
| [pGEX-4T-1](plasmids/pgex-4t-1/) | 4,969 bp | Bacterial GST fusion expression vector | Ampicillin |
| [pMAL-c2X](plasmids/pmal-c2x/) | 6,645 bp | Bacterial MBP fusion expression vector | Ampicillin |
| [pACYC184](plasmids/pacyc184/) | 4,245 bp | Low/medium-copy compatible cloning vector | Chloramphenicol + tetracycline |
| [pcDNA3.1(+)](plasmids/pcdna3-1-plus/) | 5,428 bp | Mammalian expression vector | Ampicillin (E. coli) + neomycin/G418 (mammalian) |
| [pEGFP-N1](plasmids/pegfp-n1/) | 4,733 bp | Mammalian fluorescent fusion vector | Kanamycin (E. coli) + neomycin/G418 (mammalian) |

## Plant plasmids: CaMV 35S expression vectors

Binary vectors for *Agrobacterium*-mediated plant transformation, all built
around the strong constitutive CaMV 35S promoter. Selection is listed as
bacteria / plant.

| Plasmid | Size | Type | Selection |
| --- | --- | --- | --- |
| [pBI121](plasmids/pbi121/) | 14,758 bp | Binary vector, 35S::GUS reporter | Kanamycin / kanamycin |
| [pCAMBIA1302](plasmids/pcambia1302/) | 10,549 bp | Binary vector, enhanced 35S::MCS-mgfp5 | Kanamycin / hygromycin |
| [pGreenII 0029 62-SK](plasmids/pgreenii-0029-62-sk/) | circa 4.6 kb | Small binary overexpression vector, 35S::MCS (needs pSoup) | Kanamycin / kanamycin |
| [pEarleyGate100](plasmids/pearleygate100/) | 11,650 bp | Gateway destination vector, 35S, no tag | Kanamycin / Basta |
| [pGWB5](plasmids/pgwb5/) | 17,992 bp | Gateway destination vector, 35S, C-terminal sGFP | Kanamycin / kanamycin + hygromycin |
| [pBIN61-p19](plasmids/pbin61-p19/) | circa 13.2 kb | Silencing-suppressor helper, 35S::p19 (co-infiltrate to boost expression) | Kanamycin / kanamycin |

Standard protocol: [Agrobacterium-mediated transient expression with a 35S
plasmid](protocols/agrobacterium-35s-transient-expression.md) - agro-infiltration
of *Nicotiana benthamiana*, with controls, troubleshooting and a short
overview of stable transformation. Materials & Methods sheet: [protocols/agrobacterium-35s-transient-expression-materials-and-methods.md](protocols/agrobacterium-35s-transient-expression-materials-and-methods.md).

## Plant plasmids: UBQ10 and actin promoters (35S alternatives)

CaMV 35S is strong but not always the best choice: in stable lines it can
silence in a patchy way, in transient assays expression often fades after a
few days, and in monocots such as rice it is comparatively weak. Two
classic constitutive alternatives:

- **Arabidopsis UBQ10** - moderate but prolonged expression. Grefen et al.
  (2010) showed UBQ10-driven expression stayed elevated for more than two
  weeks after transient transformation, unlike the 35S equivalent, and
  later work used UBQ10 precisely because 35S silencing made stable sensor
  lines unreliable. It can be weaker than 35S in tobacco, so it trades peak
  strength for stability and a more native expression level.
- **Rice Actin1 (Act1)** - a monocot housekeeping promoter (with its
  essential 5' intron) that is constitutively active in rice and other
  cereals, where 35S is weaker and more tissue-dependent. In the pGA
  series it is the deliberate "mild expression" option next to the strong
  maize ubiquitin vectors.

| Plasmid | Size | Type | Selection |
| --- | --- | --- | --- |
| [pUB-DEST](plasmids/pub-dest/) | 10,818 bp | Gateway destination vector, UBQ10 promoter, no tag (tagged versions exist) | Spectinomycin / Basta |
| [pGA3780](plasmids/pga3780/) | circa 13 kb | Rice binary vector, Act1 promoter::MCS, mild expression | Tetracycline / hygromycin |


## How to read the maps

- The circle is the plasmid DNA; numbers around the ring are base-pair positions.
- Coloured arcs are built-in features, labelled with their name.
- Orange = selection marker, teal = origin of replication, yellow = promoter,
  purple = cloning site, blue = tag/cleavage site, green = reporter,
  pink = regulatory element.

Maps are schematic and educational: feature order and relative sizes follow
published vector maps, but positions are approximate. Always verify against
the actual sequence file before experimental use.
