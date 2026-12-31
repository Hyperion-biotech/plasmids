# Standard protocol: Agrobacterium-mediated transient expression with a 35S plasmid

Agro-infiltration of *Nicotiana benthamiana* leaves is the workhorse assay
for plant molecular biology: *Agrobacterium tumefaciens* carrying a binary
vector with a CaMV 35S expression cassette (for example
[pBI121](../plasmids/pbi121/), [pCAMBIA1302](../plasmids/pcambia1302/),
[pGreenII 0029 62-SK](../plasmids/pgreenii-0029-62-sk/),
[pEarleyGate100](../plasmids/pearleygate100/) or
[pGWB5](../plasmids/pgwb5/)) is infiltrated into the leaf, and the T-DNA is
expressed transiently in the infiltrated cells within 2-4 days - no stable
transformation needed.

> **Safety / GMO note:** *Agrobacterium* carrying recombinant T-DNA and the
> infiltrated plants are genetically modified organisms. Only do this work
> in a recognised/licensed GMO facility, follow your local contained-use
> rules, and autoclave or otherwise decontaminate all plant and bacterial
> waste before disposal. Never release infiltrated plants or bacteria into
> the environment.

Materials & Methods sheet: [agrobacterium-35s-transient-expression-materials-and-methods.md](agrobacterium-35s-transient-expression-materials-and-methods.md)

## Materials

- *A. tumefaciens* strain suited to transient expression, e.g. GV3101
  (for pGreen vectors: GV3101 carrying the pSoup helper plasmid), LBA4404
  or EHA105, transformed with your 35S binary vector
- *N. benthamiana* plants, 4-6 weeks old, healthy and well watered
  (water the day before infiltration; do not infiltrate stressed plants)
- LB or YEP medium + the antibiotics for your vector (e.g. kanamycin
  50 ug/mL; add rifampicin/gentamicin/tetracycline as your strain and
  helper plasmid require)
- Infiltration buffer: 10 mM MES pH 5.6, 10 mM MgCl2, 150-200 uM
  acetosyringone (add fresh from a DMSO stock)
- 1 mL needleless syringes, marker pen, labels
- Optional: silencing suppressor construct (e.g. [pBIN61-p19](../plasmids/pbin61-p19/),
  35S::p19) as a separate *Agrobacterium* culture

## Controls (always include)

| Control | Purpose |
| --- | --- |
| Empty vector (same backbone, no insert) | Background / infiltration effect |
| 35S::GFP positive control (e.g. empty pCAMBIA1302, or 35S::GFP in pGreenII 0029 62-SK) | Confirms infiltration and expression worked; visible under blue/UV light |
| Buffer only (no bacteria) | Leaf damage from infiltration itself |
| Uninfiltrated leaf area | Baseline for imaging / assays |

## Procedure

### Day -2 to -1: grow the bacteria

1. Streak or inoculate *Agrobacterium* carrying your 35S construct on LB
   agar with the correct antibiotics; incubate 2 days at 28 C.
2. Inoculate a single colony into 5-10 mL LB + antibiotics; shake
   overnight (16-24 h) at 28 C, 200 rpm.

### Day 0: prepare and infiltrate

3. Pellet the culture (10 min, 3,000-4,000 x g, room temperature) and
   resuspend in infiltration buffer.
4. Adjust to the target OD600. Typical starting points:
   - Expression/localisation of a single construct: **OD600 0.4-0.8**
   - Co-infiltration of several constructs: **OD600 0.2-0.4 each**
     (keep the total at or below about 1.0)
   - With a p19 silencing suppressor: p19 culture at **OD600 0.1-0.2**
   - Sensitive assays (e.g. cell-death readouts): start lower, OD600 0.1-0.2,
     and titrate.
5. Incubate the resuspended bacteria **1-3 h at room temperature** in the
   dark. The acetosyringone induces the virulence (*vir*) genes needed for
   T-DNA transfer.
6. Mark the leaf areas to infiltrate on the underside of fully expanded
   leaves (usually the 3rd-5th leaf from the top). Avoid the midrib.
7. Press the needleless syringe gently against the underside of the leaf,
   support the top side with a finger, and slowly push the suspension in
   until the area darkens (liquid filling the intercellular spaces).
   Infiltrate each construct in a separate marked sector; use a fresh
   syringe per construct.
8. Return plants to the growth chamber (about 22-25 C, 16 h light).
   Keep humidity moderate; do not seal plants in plastic for long periods.

### Day 2-4: score expression

9. Check the 35S::GFP control under blue light / fluorescence imaging
   from 48 h onwards; expression usually peaks at **2-4 days** post
   infiltration.
10. Harvest infiltrated tissue for your assay (microscopy, western blot,
    GUS staining for pBI121, luciferase, RNA/protein extraction) at the
    time point that fits the readout; record OD600, leaf position and
    days post infiltration for every sample.

## Troubleshooting

| Problem | Likely cause | Fix |
| --- | --- | --- |
| No GFP in positive control | Dead/old bacteria, wrong antibiotics, plasmid lost | Fresh culture, verify plasmid by colony PCR/miniprep; for pGreen check pSoup is present (tetracycline) |
| Weak expression | OD600 too low, old plants, no acetosyringone | Raise OD600 towards 0.8, use 4-6-week plants, add acetosyringone fresh, add p19 |
| Leaf necrosis / collapse | OD600 too high, buffer pH wrong, harsh infiltration | Lower OD600, check MES pH 5.6, infiltrate gently, avoid midrib |
| Patchy infiltration | Dry leaves, air in syringe | Water plants the day before, expel air, infiltrate slowly |
| Expression fades after day 3 | Gene silencing | Co-infiltrate 35S::p19, score earlier (day 2-3) |
| Contamination on plates | Wrong antibiotic combination | Match selection to vector + strain markers (see each plasmid page) |

## Stable transformation (overview)

The same binary vectors are used for stable transformation, where the
T-DNA integrates into the plant genome and transformants are selected
with the plant marker on the vector (kanamycin, hygromycin or Basta):

- **Floral dip** (*Arabidopsis*): dip flowering plants in an
  *Agrobacterium* suspension (OD600 about 0.8 in 5% sucrose + 0.05%
  Silwet L-77), harvest seed, select T1 seedlings on the appropriate
  antibiotic/herbicide.
- **Explant transformation** (tobacco, tomato, many crops): co-cultivate
  leaf discs or callus with *Agrobacterium* (OD600 about 0.2-0.5, with
  acetosyringone), then regenerate shoots on selective medium with a
  counter-selection antibiotic (e.g. cefotaxime/timentin) to kill the
  bacteria.
- Confirm integration and expression in T1/T2 generations (PCR, reporter
  assay, segregation of the selectable marker) before calling a line
  transgenic.

## References

- Hellens et al. (2005), *Plant Methods* 1:13 - transient expression vectors
- Sparkes et al. (2006), *Nature Protocols* 1:2019-2025 - agro-infiltration
  for protein localisation in *N. benthamiana*
- Clough & Bent (1998), *The Plant Journal* 16:735-743 - floral dip
- Earley et al. (2006), *The Plant Journal* 45:616-629 - pEarleyGate vectors
