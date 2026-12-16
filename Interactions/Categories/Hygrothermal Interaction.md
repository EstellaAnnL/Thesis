# Hygrothermal Interaction

[[Interactions/Material Interaction & Temporal Behaviour]]

Moisture uptake, release, transfer and buffering, vapour transport, drying and thermal boundary conditions in coupled assemblies or relevant comparators.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P17 Hydric performance of timber–earth walls\|P17 Hydric performance of timber–earth walls]] | Direct experiment | Material tests and a climatic chamber separate constituent hygric properties from wall-scale response. **Extraction:** Moisture buffering and transport measured in a timber-framed earth-brick wall. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | Mortar tests | Vapour resistance and drying indices distinguish earth repair mortar formulations. **Extraction:** Unrestrained mortar shrinkage and vapour resistance in the timber repair study. |
| [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] | Direct | Six years of monitoring across replacement infills and finishes. Shares the Historic England programme with Studies R07 and R08. |
| [[Studies/R07 Initial monitoring of timber frame infill\|R07 Initial monitoring of timber frame infill]] | Direct | Wind-driven rain, junction orientation and relative drying in the initial monitoring period. |
| [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Direct | Later observations of possible condensation in the same programme as Studies R05 and R07. |
| [[Studies/R09 Hygrothermal performance of wood fibre and clay\|R09 Hygrothermal performance of wood fibre and clay]] | Analogous | Moisture and mould risk in a wood-fibre and clay envelope. |

## How does moisture move through the assembly?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P17 Hydric performance of timber–earth walls\|P17 Hydric performance of timber–earth walls]] | [[Studies/R05 Long-term monitoring of timber frame infill\|R05 Long-term monitoring of timber frame infill]] and [[Studies/R07 Initial monitoring of timber frame infill\|R07 Initial monitoring of timber frame infill]] and [[Studies/R08 Moisture in timber frame retrofits\|R08 Moisture in timber frame retrofits]] | Compare chamber tests with wall monitoring under rain and seasonal exposure. Track moisture at the junction, drying time and possible condensation. |

## Evidence graph preview

```base
filters:
  and:
    - file.inFolder("Studies")
    - '!file.name.endsWith(" 2")'
    - or:
        - file.hasLink(this.file)
        - this.file.hasLink(file)
views:
  - type: base-graph
    name: Linked evidence
    depth: 0
    height: 480
    showUnresolved: false
    includeAttachments: false
    showOrphans: true
    customGroups:
      - name: Timber only · High digitalization
        property: formula.timberHigh
        value: ""
        color: "#f09a45"
      - name: Clay and earth only · High digitalization
        property: formula.earthHigh
        value: ""
        color: "#e66ca0"
      - name: Timber and earth · Low digitalization
        property: formula.hybridLow
        value: ""
        color: "#62c2ab"
      - name: Timber and earth · High digitalization
        property: formula.hybridHigh
        value: ""
        color: "#a78bfa"
formulas:
  timberHigh: 'file.hasTag("graph/timber-only") && file.hasTag("graph/high-digitalization")'
  earthHigh: 'file.hasTag("graph/earth-only") && file.hasTag("graph/high-digitalization")'
  hybridLow: 'file.hasTag("graph/timber-earth") && file.hasTag("graph/low-digitalization")'
  hybridHigh: 'file.hasTag("graph/timber-earth") && file.hasTag("graph/high-digitalization")'
```

## Questions from the animated deck

The animated deck pairs these cases with questions for the thesis.

- [[Studies/P03 TerraTimber#Animated deck case match|TerraTimber]]. How could temporary or sustained moisture exchange between materials expand the design space for adaptive fabrication?

## Radial literature and project records

These links are topic matches based on the deck’s titles and annotations, including methodological and single-material comparators. See the study for the material system and evidence scope. The four highlighted cases are listed in the preceding section. A record can appear in several categories.

### Wood sorption, drying and moisture-dependent material response

- [[Studies/P116 4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin|4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin]]
- [[Studies/P37 4D Printing Wood Fibre Biocomposites|4D Printing Wood Fibre Biocomposites]]
- [[Studies/P151 A three-dimensional numerical analysis of moisture flow in wood and of the wood’s hygro-mechanical and visco-elastic behaviour|A three-dimensional numerical analysis of moisture flow in wood and of the wood’s hygro-mechanical and visco-elastic behaviour]]
- [[Studies/P110 Bending responses of self-shaping wood bilayers comparison between adsorption and desorption processes|Bending responses of self-shaping wood bilayers: comparison between adsorption and desorption processes]]
- [[Studies/P113 Biological, physical and morphological factors for the programming of a novel microbial hygromorphic material|Biological, physical and morphological factors for the programming of a novel microbial hygromorphic material]]
- [[Studies/P127 Cellulose A Review of Water Interactions, Applications in Composites, and Water Treatment|Cellulose: A Review of Water Interactions, Applications in Composites, and Water Treatment]]
- [[Studies/P33 Constitutive Rheological Model for Wood|Constitutive Rheological Model for Wood]]
- [[Studies/P109 Controllable Deformation A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure|Controllable Deformation: A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure]]
- [[Studies/P148 Effect of Cyclic Humidity Exposure On Moisture Diffusion In Wood|Effect of Cyclic Humidity Exposure On Moisture Diffusion In Wood]]
- [[Studies/P129 Effect of Material Extrusion Process Parameters to Enhance Water Vapour Adsorption Capacity of PLA Wood Composite Printed Parts|Effect of Material Extrusion Process Parameters to Enhance Water Vapour Adsorption Capacity of PLA/Wood Composite Printed Parts]]
- [[Studies/P118 Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies|Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies]]
- [[Studies/P134 Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition|Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition]]
- [[Studies/P120 Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries|Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries]]
- [[Studies/P150 From elasticity to creep orthotropic moisture-dependent rheology of Norway spruce|From elasticity to creep: orthotropic moisture-dependent rheology of Norway spruce]]
- [[Studies/P32 Handcrafted Compliant Wood Models|Handcrafted Compliant Wood Models]]
- [[Studies/P149 Hygro-mechanically coupled modelling of creep in wooden structures, Part I Mechanics|Hygro-mechanically coupled modelling of creep in wooden structures, Part I: Mechanics]]
- [[Studies/P143 Hygro-mechanically coupled modelling of creep in wooden structures, Part II Influence of moisture content|Hygro-mechanically coupled modelling of creep in wooden structures, Part II: Influence of moisture content]]
- [[Studies/P108 Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators|Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators]]
- [[Studies/P44 Hygroscopic Swelling Timber Joinery|Hygroscopic Swelling Timber Joinery]]
- [[Studies/P122 Hygroscopy and adaptive architectural façades an overview|Hygroscopy and adaptive architectural façades: an overview]]
- [[Studies/P43 HygroShape Flat-Pack Self-Shaping|HygroShape Flat-Pack Self-Shaping]]
- [[Studies/P13 HygroShell|HygroShell In-Situ Self-Shaping]]
- [[Studies/P14 Wangen Tower|Large-Scale Self-Shaping Wood (Grönquist)]]
- [[Studies/P147 Longitudinal Mechano-Sorptive Creep Behavior of Chinese Fir in Tension during Moisture Adsorption Processes|Longitudinal Mechano-Sorptive Creep Behavior of Chinese Fir in Tension during Moisture Adsorption Processes]]
- [[Studies/P115 Mechanics of a Biomimetic Moisture Sensitive Actuator Based on Compression Wood|Mechanics of a Biomimetic Moisture Sensitive Actuator Based on Compression Wood]]
- [[Studies/P132 Mechanosorptive creep of Norway spruce on the tissue scale perpendicular to grain|Mechanosorptive creep of Norway spruce on the tissue scale perpendicular to grain]]
- [[Studies/P49 ML Self-Shaping Wood Bilayer Prediction|ML Self-Shaping Wood Bilayer Prediction]]
- [[Studies/P136 Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements|Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements]]
- [[Studies/P131 Modelling the viscoelastic mechanosorptive behaviour of Norway spruce under long-term compression perpendicular to the grain|Modelling the viscoelastic mechanosorptive behaviour of Norway spruce under long-term compression perpendicular to the grain]]
- [[Studies/P140 Moisture Induced Deformations in Glulam Members - Experiments and 3-D Finite Element Model|Moisture Induced Deformations in Glulam Members - Experiments and 3-D Finite Element Model]]
- [[Studies/P38 Moisture-Dependent CZM Fracture in Wood|Moisture-Dependent CZM Fracture in Wood]]
- [[Studies/P133 Moisture-dependent, viscoelastic creep of European beech wood in longitudinal direction|Moisture-dependent, viscoelastic creep of European beech wood in longitudinal direction]]
- [[Studies/P138 Moisture-Induced Strains and Stresses in Wood|Moisture-Induced Strains and Stresses in Wood]]
- [[Studies/P146 Numerical analysis of moisture-induced strains and stresses in glued-laminated timber|Numerical analysis of moisture-induced strains and stresses in glued-laminated timber]]
- [[Studies/P144 Numerical tools for moisture-stress and fracture analysis of timber structures|Numerical tools for moisture-stress and fracture analysis of timber structures]]
- [[Studies/P24 Programming material compliance and actuation|Programming material compliance and actuation: hybrid additive fabrication of biocomposite structures for large-scale self-shaping]]
- [[Studies/P40 Self-Shaping Wood Gridshell Analysis|Self-Shaping Wood Gridshell Analysis]]
- [[Studies/P128 The Design of 4D‐Printed Hygromorphs State‐of‐the‐Art and Future Challenges|The Design of 4D‐Printed Hygromorphs: State‐of‐the‐Art and Future Challenges]]
- [[Studies/P42 Time-Dependent Wood Humidity Creep Model|Time-Dependent Wood Humidity Creep Model]]
- [[Studies/P39 Upscaled Hygromorphic Wood Actuators|Upscaled Hygromorphic Wood Actuators]]
- [[Studies/P112 Upscaling of wood bilayers design principles for controlling shape change and increasing moisture change rate|Upscaling of wood bilayers: design principles for controlling shape change and increasing moisture change rate]]
- [[Studies/P124 Wood Embedded Responsiveness|Wood: Embedded Responsiveness]]

### Moisture buffering, heat transfer and transport in earth and envelopes

- [[Studies/P336 1 HYGRO-THERMO-MECHANICAL PROPERTIES OF EARTHEN MATERIALS FOR CONSTRUCTION A LITERATURE REVIEW|1 HYGRO-THERMO-MECHANICAL PROPERTIES OF EARTHEN MATERIALS FOR CONSTRUCTION: A LITERATURE REVIEW]]
- [[Studies/P371 3D printing technology with natural materials an analysis of research and applications focused on the thermal performance of buildings|3D printing technology with natural materials: an analysis of research and applications focused on the thermal performance of buildings]]
- [[Studies/P282 3D-printed clay components with high surface area for passive indoor moisture buffering|3D-printed clay components with high surface area for passive indoor moisture buffering]]
- [[Studies/P270 A Procedure to Measure the in-Situ Hygrothermal Behavior of Earth Walls|A Procedure to Measure the in-Situ Hygrothermal Behavior of Earth Walls]]
- [[Studies/P265 A review on the buffering capacity of earth building materials|A review on the buffering capacity of earth building materials]]
- [[Studies/P292 Acoustical properties of hemp concretes for buildings thermal insulation Application to clay and lime binders|Acoustical properties of hemp concretes for buildings thermal insulation: Application to clay and lime binders]]
- [[Studies/P344 Adobe Blocks Reinforced with Vegetal Fibres Mechanical and Thermal Characterisation|Adobe Blocks Reinforced with Vegetal Fibres: Mechanical and Thermal Characterisation]]
- [[Studies/P300 An innovative drying method for on-site and precast walls – Efficiency in accelerating the drying of reduced-scale earth-lime-hemp composites|An innovative drying method for on-site and precast walls – Efficiency in accelerating the drying of reduced-scale earth-lime-hemp composites]]
- [[Studies/P287 An inverse modelling approach to estimate the hygric parameters of clay-based masonry during a Moisture Buffer Value test|An inverse modelling approach to estimate the hygric parameters of clay-based masonry during a Moisture Buffer Value test]]
- [[Studies/P233 An investigation of the thermal properties of hemp and clay monolithic walls|An investigation of the thermal properties of hemp and clay monolithic walls]]
- [[Studies/P327 Assessment of hygrothermal characteristics of earthen materials|Assessment of hygrothermal characteristics of earthen materials]]
- [[Studies/P269 Biopolymers impact on hygrothermal properties of rammed earth from material to building scale|Biopolymers impact on hygrothermal properties of rammed earth: from material to building scale]]
- [[Studies/P264 Characterization of hygrothermal transfers in the unfired earth|Characterization of hygrothermal transfers in the unfired earth]]
- [[Studies/P74 Clay-Sunflower Straw Bio-Composites|Clay-Sunflower/Straw Bio-Composites]]
- [[Studies/P65 Clay-Tannin Geomaterial Ageing|Clay-Tannin Geomaterial Ageing]]
- [[Studies/P338 Climate-adaptive hygrothermal optimization of heavy cob walls based on thickness sensitivity analysis and TOPSIS method|Climate-adaptive hygrothermal optimization of heavy cob walls based on thickness sensitivity analysis and TOPSIS method]]
- [[Studies/P10 CobBauge|CobBauge Dual-Density Earth-Fiber]]
- [[Studies/P267 Conditions affecting the moisture buffering measurement performed on compressed earth blocks|Conditions affecting the moisture buffering measurement performed on compressed earth blocks]]
- [[Studies/P275 Development of bio-based earth products for healthy and sustainable buildings characterization of microbiological, mechanical and hygrothermal properties|Development of bio-based earth products for healthy and sustainable buildings: characterization of microbiological, mechanical and hygrothermal properties]]
- [[Studies/P274 Direct measurement of effective moisture buffering penetration depths in clay plasters|Direct measurement of effective moisture buffering penetration depths in clay plasters]]
- [[Studies/P337 Earth-Based Building Incorporating Sargassum muticum Seaweed Mechanical and Hygrothermal Performances|Earth-Based Building Incorporating Sargassum muticum Seaweed: Mechanical and Hygrothermal Performances]]
- [[Studies/P340 Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks|Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks]]
- [[Studies/P348 Effect of temperature on the sorption curves of earthen materials|Effect of temperature on the sorption curves of earthen materials]]
- [[Studies/P262 Evaluation of Rammed Earth Assemblies as Thermal Mass Through Whole-Building Simulation|Evaluation of Rammed Earth Assemblies as Thermal Mass Through Whole-Building Simulation]]
- [[Studies/P293 Experimental assessment of hygrothermal properties of clay – sunflower (helianthus annuus) and rape straw (brassica napus) bio-composites|Experimental assessment of hygrothermal properties of clay – sunflower (helianthus annuus) and rape straw (brassica napus) bio-composites]]
- [[Studies/P273 Experimental Characterization of Raw Earth Properties for Modeling Their Hygrothermal Behavior|Experimental Characterization of Raw Earth Properties for Modeling Their Hygrothermal Behavior]]
- [[Studies/P350 Exploring the integration of bio-based thermal insulations in compressed earth blocks walls|Exploring the integration of bio-based thermal insulations in compressed earth blocks walls]]
- [[Studies/P318 Factors Influencing the Thermo-Hydro-Mechanical Behavior of Unstabilized Rammed Earth Walls|Factors Influencing the Thermo-Hydro-Mechanical Behavior of Unstabilized Rammed Earth Walls]]
- [[Studies/P82 Gradient Multimaterial Clay-Fiber AM|Gradient Multimaterial Clay-Fiber AM]]
- [[Studies/P291 Hemp-clay building materials - An investigation on acoustic, thermal and mechanical properties|Hemp-clay building materials - An investigation on acoustic, thermal and mechanical properties]]
- [[Studies/P78 Hemp-Clay Hygric & Thermal Composites|Hemp-Clay Hygric & Thermal Composites]]
- [[Studies/P227 Heritage Earth Construction and Hygrothermal Comfort The Challenge of Rebuilding in Central Chile|Heritage Earth Construction and Hygrothermal Comfort: The Challenge of Rebuilding in Central Chile]]
- [[Studies/P278 Hygrothermal Behavior of Clay - Sunflower (Helianthus annuus) and Rape Straw (Brassica napus) Plaster Bio-Composites for Building Insulation|Hygrothermal Behavior of Clay - Sunflower (Helianthus annuus) and Rape Straw (Brassica napus) Plaster Bio-Composites for Building Insulation]]
- [[Studies/P277 Hygrothermal Behavior of Earth-Based Materials Experimental and Numerical Analysis|Hygrothermal Behavior of Earth-Based Materials: Experimental and Numerical Analysis]]
- [[Studies/P260 Hygrothermal Behaviour of a Straw-Insulated Exterior Wall Field Study in a Nordic Climate|Hygrothermal Behaviour of a Straw-Insulated Exterior Wall: Field Study in a Nordic Climate]]
- [[Studies/P279 Hygrothermal performance of clay- and air lime-based sustainable 3D printed mortars|Hygrothermal performance of clay- and air lime-based sustainable 3D printed mortars]]
- [[Studies/R09 Hygrothermal performance of wood fibre and clay|Hygrothermal performance of natural building materials: Simulations and field monitoring of a case study home made of wood fiber insulation and clay]]
- [[Studies/P295 Hygrothermal properties of light-earth building materials|Hygrothermal properties of light-earth building materials]]
- [[Studies/P341 Improvement of Cob Thermal Inertia by Latent Heat Storage and its Implication on Energy Consumption|Improvement of Cob Thermal Inertia by Latent Heat Storage and its Implication on Energy Consumption]]
- [[Studies/P272 Influence of Non-Constant Hygrothermal Parameters on Heat and Moisture Transfer in Rammed Earth Walls|Influence of Non-Constant Hygrothermal Parameters on Heat and Moisture Transfer in Rammed Earth Walls]]
- [[Studies/P335 Instrumentation and real-time hygrothermal monitoring of a double-layer Cob prototype and condensation risk assessment|Instrumentation and real-time hygrothermal monitoring of a double-layer Cob prototype and condensation risk assessment]]
- [[Studies/P236 Integrating prefabricated straw bale panels into timber framed housing in cold climate urban contexts|Integrating prefabricated straw bale panels into timber framed housing in cold climate urban contexts]]
- [[Studies/P329 Investigation of Cob construction Review of mix designs, structural characteristics, and hygrothermal behaviour|Investigation of Cob construction: Review of mix designs, structural characteristics, and hygrothermal behaviour]]
- [[Studies/P59 Light Straw Clay Timber Stud Envelopes|Light Straw Clay Timber Stud Envelopes]]
- [[Studies/P235 Material characterisation and hygrothermal modelling of prefabricated light earth elements prior to field validation|Material characterisation and hygrothermal modelling of prefabricated light earth elements prior to field validation]]
- [[Studies/P68 Moisture Buffering of Unfired Clay|Moisture Buffering of Unfired Clay]]
- [[Studies/P343 Monitoring of drying kinetics evolution and hygrothermal properties of new earth-based materials using climatic chamber simulation|Monitoring of drying kinetics evolution and hygrothermal properties of new earth-based materials using climatic chamber simulation]]
- [[Studies/P67 NORDTEST Moisture Buffer Value Protocol|NORDTEST Moisture Buffer Value Protocol]]
- [[Studies/P328 Numerical analysis of heavy cob walls’ hygrothermal behavior|Numerical analysis of heavy cob walls’ hygrothermal behavior]]
- [[Studies/P285 Prediction of Wall and Indoor Hygrothermal Properties of Rammed Earth Folk House in Northwest Sichuan|Prediction of Wall and Indoor Hygrothermal Properties of Rammed Earth Folk House in Northwest Sichuan]]
- [[Studies/P69 Raw Earth Hygrothermal Review|Raw Earth Hygrothermal Review]]
- [[Studies/P334 Recent Advancements on the Effect of Bio-Stabilisation on the Mechanical and Hygrothermal Properties of Earthen Building Materials|Recent Advancements on the Effect of Bio-Stabilisation on the Mechanical and Hygrothermal Properties of Earthen Building Materials]]
- [[Studies/P320 Structural behaviour of unstabilized rammed earth constructions submitted to hygroscopic conditions|Structural behaviour of unstabilized rammed earth constructions submitted to hygroscopic conditions]]
- [[Studies/P330 Sustainable Earthen Construction A Meta-Analytical Review of Environmental, Mechanical, and Thermal Performance|Sustainable Earthen Construction: A Meta-Analytical Review of Environmental, Mechanical, and Thermal Performance]]
- [[Studies/P286 The Implications of Non-Constant Hygrothermal Parameters on Heat and Moisture Transfer in Rammed Earth Walls Across Diverse Climate Zones|The Implications of Non-Constant Hygrothermal Parameters on Heat and Moisture Transfer in Rammed Earth Walls Across Diverse Climate Zones]]
- [[Studies/P271 The Influence of Clay Structures to the Hygrothermal Component of the Indoor Environment|The Influence of Clay Structures to the Hygrothermal Component of the Indoor Environment]]
- [[Studies/P284 The influence of different clay sand ratios on the hygrothermal properties of earthen plasters in the Maijishan Grottoes|The influence of different clay/sand ratios on the hygrothermal properties of earthen plasters in the Maijishan Grottoes]]
- [[Studies/P331 Thermal Monitoring and Simulation of Earthen Buildings. A Review|Thermal Monitoring and Simulation of Earthen Buildings. A Review]]
- [[Studies/P351 Thermal performance exploration of 3D printed cob|Thermal performance exploration of 3D printed cob]]
- [[Studies/P304 Thermal Performance of Clay and Millet Waste Compressed Earth Blocks Stabilized with Cement|Thermal Performance of Clay and Millet Waste Compressed Earth Blocks Stabilized with Cement]]
- [[Studies/P268 Thermal performance of fired and unfired earth bricks walls|Thermal performance of fired and unfired earth bricks walls]]
- [[Studies/P294 Thermal Performance of Light Clay Materials A Volume-based Comparison of Hemp and Straw Fibers|Thermal Performance of Light Clay Materials: A Volume-based Comparison of Hemp and Straw Fibers]]
- [[Studies/P283 Thermophysical Characteristics of Clay for Efficient Rammed Earth Wall Construction|Thermophysical Characteristics of Clay for Efficient Rammed Earth Wall Construction]]
- [[Studies/P280 Towards hygrothermal characterization of rammed earth with small-scale dynamic methods|Towards hygrothermal characterization of rammed earth with small-scale dynamic methods]]
- [[Studies/P303 Ultralight Earth Insulation Materials An experimental investigation of temperature-dependent thermal conductivity in four new vernacular bio-based composites|Ultralight Earth Insulation Materials: An experimental investigation of temperature-dependent thermal conductivity in four new vernacular bio-based composites]]
- [[Studies/R04 Wattle and daub review|Wattle & Daub Mechanics & Durability]]
