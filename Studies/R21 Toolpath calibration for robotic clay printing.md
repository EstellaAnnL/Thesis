---
title: "Toolpath Design Calibration for Robotic Spatial Printing with Supervised Learning"
evidence_type: "Clay lattice printing experiment and analogous process evidence"
source: "https://doi.org/10.1007/978-3-032-22607-5_24"
miro_item: ""
radial_evidence_basis: "Existing study note"
---

# Toolpath calibration for robotic clay printing

**Authors** · Sulaiman Alothman, Hanspeter Pfister and Martin Bechthold

**Map case** · CS4 in [[State of the art]]

## Aim and methods

Predict wet deflection in spatially printed clay lattices and compensate for it in the digital toolpath. The study uses layer geometry from printed samples to train supervised models and deploys the trained model in a design environment. The reported validation concerns brick-sized lattices up to six layers. [Chapter, results and discussion](https://www.researchgate.net/publication/406342566_Toolpath_Design_Calibration_for_Robotic_Spatial_Printing_with_Supervised_Learning)

<!-- original study figures -->
![Figure 16](../Figures/Study%20images/R21-source-1.jpg)

*Figure 16, PDF page 15.* [Original publication](<https://link.springer.com/content/pdf/10.1007/978-3-032-22607-5_24.pdf?error=cookies_not_supported&code=5ef1d5ff-241b-4a93-836f-c8826c51097a#page=15>)

![Figure 4](../Figures/Study%20images/R21-source-2.jpg)

*Figure 4, PDF page 5.* [Original publication](<https://link.springer.com/content/pdf/10.1007/978-3-032-22607-5_24.pdf?error=cookies_not_supported&code=5ef1d5ff-241b-4a93-836f-c8826c51097a#page=5>)
<!-- end original study figures -->

## Design implications

Use this method as a precedent for calibrating a model from geometry measurements and then setting an experimental schedule in advance. Evaluate live adaptation separately by recording when a measurement from the current specimen changes an action on that specimen. The related dissertation describes a real-time scanning workflow as well as a pre-fabrication model. Cite each result at the level of the method actually tested. [Harvard dissertation record](https://dash.harvard.edu/collections/73120379-4b9f-6bd4-e053-0100007fdf3b?f.author=Alothman%2C+Sulaiman+F+S+A+A%2Cequals&f.dateAccessioned.max=2023&f.dateAccessioned.min=2023&query=%22DDes%22&spc.page=1&view=grid)

**Related notes** · [[Evidence synthesis|Fabrication timing]] · [[Materials/Clay and Earth]]

## Research graph classification

[[Materials/Clay and Earth]] · [[Research Graph/Research Areas/Prediction and Inverse Design]] · [[Research Graph/Research Areas/Adaptive Fabrication Framework]]

Radial records already represented here by DOI · `alothman_2026_spatial_clay_ml`

[[Research Graph/Fabrication Levels/High Digitalization]]

## Digitalization classification

Provisional mapping from radial capability and workflow metadata. Check the source method before using the assignment as a research finding.

#graph/earth-only #graph/high-digitalization

## Animated deck case match

CS4 · Harvard University · MaP+S / GSD / SEAS

[[Interactions/Categories/Differential Deformation|Differential Deformation]] · [[Interactions/Categories/Coupled Material Behaviour|Coupled Material Behaviour]]

**Research question from the deck** · How could adaptive deposition respond to a substrate that changes shape during fabrication?

[Project documentation](<https://research.gsd.harvard.edu/maps/2024/03/08/robotic-spatial-printing-at-robarch-2024/>) · [Case image](<https://research.gsd.harvard.edu/maps/files/2024/11/img1-683x1024-3.jpg>)

The deck assigns C8 to this case. The chapter supports design-time toolpath compensation from prior scans. See Aim and methods above for the scope of the reported validation.
