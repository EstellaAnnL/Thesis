# Coupled Material Behaviour

[[Interactions/Material Interaction & Temporal Behaviour]]

How the response of one constituent changes or constrains another, including self-shaping, reinforcement, regional compliance and shape locking.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | Prototype | The basket and earth fill depend on the fit between flexible willow rods and deposited earth. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | Prototype and slip tests | Winding and clay application combine with reclaimed wood. The beam experiments help distinguish restraint and slip. **Extraction:** Fibre winding and clay application with slip investigated in the hybrid beam. |
| [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]] | Direct analogue | Shrinkage in one material bends the attached carrier. **Extraction:** Drying clay changes curvature through adhesion to a carrier. |
| [[Studies/P24 Programming material compliance and actuation\|P24 Programming material compliance and actuation]] | Direct analogue | The actuator and regions of different stiffness together determine where the component bends. **Extraction:** Changing humidity activates wood in a hybrid component with spatially varied stiffness. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | Related evidence | Compare composite action through slab connectors with load sharing between timber frames and earth panels. Track slip, stiffness and damage by loading mode. |
| [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] | Direct | Frame confinement and load transfer under monotonic in-plane loading. |
| [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Direct | Confinement and damage redistribution under cyclic in-plane loading. |
| [[Studies/R16 Timber inclusions in earth masonry\|R16 Timber inclusions in earth masonry]] | Direct | Effect of timber reinforcement on deformation and damage in earth masonry. |

## How do the materials work together?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare how a willow network retains earth with how a timber perimeter restrains earth panels under shear. Compare the role of restraint at each scale. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | [[Studies/R16 Timber inclusions in earth masonry\|R16 Timber inclusions in earth masonry]] | Compare how timber and fibre contribute to the behaviour of hybrid beams with how timber inclusions change deformation and damage in earth masonry. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare composite action through slab connectors with load sharing between timber frames and earth panels. Track slip, stiffness and damage by loading mode. |

## Evidence graph preview

```base
filters:
  and:
    - file.inFolder("Studies")
    - '!file.name.endsWith(" 2")'
    - or:
        - file.hasLink(this.file)
        - this.file.hasLink(file)
formulas:
  timberHigh: file.hasTag("graph/timber-only") && file.hasTag("graph/high-digitalization")
  earthHigh: file.hasTag("graph/earth-only") && file.hasTag("graph/high-digitalization")
  hybridLow: file.hasTag("graph/timber-earth") && file.hasTag("graph/low-digitalization")
  hybridHigh: file.hasTag("graph/timber-earth") && file.hasTag("graph/high-digitalization")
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
    nodeSize: 1.5

```

## Questions from the animated deck

The animated deck pairs these cases with questions for the thesis.

- [[Studies/R20 Robotic Reversible Timber Beam#Animated deck case match|Robotic Reversible Timber Beam]]. How could feedback-driven fabrication account for the behaviour of multiple interacting materials?
- [[Studies/R21 Toolpath calibration for robotic clay printing#Animated deck case match|Toolpath calibration for robotic clay printing]]. How could adaptive deposition respond to a substrate that changes shape during fabrication?

## Radial literature and project records

These links are topic matches based on the deck’s titles and annotations, including methodological and single-material comparators. See the study for the material system and evidence scope. The four highlighted cases are listed in the preceding section. A record can appear in several categories.

### Hygromorphic composites, shape restraint and locking

- [[Studies/P116 4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin|4D Printing of Hygroscopic Wood Based Actuators for Climate Responsive Skin]]
- [[Studies/P37 4D Printing Wood Fibre Biocomposites|4D Printing Wood Fibre Biocomposites]]
- [[Studies/P110 Bending responses of self-shaping wood bilayers comparison between adsorption and desorption processes|Bending responses of self-shaping wood bilayers: comparison between adsorption and desorption processes]]
- [[Studies/P109 Controllable Deformation A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure|Controllable Deformation: A 4D-Printing Simulation Framework for Porosity-Driven Hygromorphic Bilayer Structure]]
- [[Studies/P118 Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies|Fast and Reversible Bistable Hygroscopic Actuators for Architectural Applications Based on Plant Movement Strategies]]
- [[Studies/P120 Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries|Four-Dimensional Multistep Vertical Printing for Hygroresponsive Shape Change with Nonplanar Rest-State Geometries]]
- [[Studies/P108 Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators|Hygromorphic Response Dynamics of 3D-Printed Wood-PLA Composite Bilayer Actuators]]
- [[Studies/P44 Hygroscopic Swelling Timber Joinery|Hygroscopic Swelling Timber Joinery]]
- [[Studies/P43 HygroShape Flat-Pack Self-Shaping|HygroShape Flat-Pack Self-Shaping]]
- [[Studies/P13 HygroShell|HygroShell In-Situ Self-Shaping]]
- [[Studies/P14 Wangen Tower|Large-Scale Self-Shaping Wood (Grönquist)]]
- [[Studies/P49 ML Self-Shaping Wood Bilayer Prediction|ML Self-Shaping Wood Bilayer Prediction]]
- [[Studies/P117 Modeling and design of thin bending wooden bilayers|Modeling and design of thin bending wooden bilayers]]
- [[Studies/P136 Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements|Modelling the hygro-mechanical creep behaviour of FRP reinforced timber elements]]
- [[Studies/P24 Programming material compliance and actuation|Programming material compliance and actuation: hybrid additive fabrication of biocomposite structures for large-scale self-shaping]]
- [[Studies/P40 Self-Shaping Wood Gridshell Analysis|Self-Shaping Wood Gridshell Analysis]]
- [[Studies/P128 The Design of 4D‐Printed Hygromorphs State‐of‐the‐Art and Future Challenges|The Design of 4D‐Printed Hygromorphs: State‐of‐the‐Art and Future Challenges]]
- [[Studies/P39 Upscaled Hygromorphic Wood Actuators|Upscaled Hygromorphic Wood Actuators]]
- [[Studies/P112 Upscaling of wood bilayers design principles for controlling shape change and increasing moisture change rate|Upscaling of wood bilayers: design principles for controlling shape change and increasing moisture change rate]]
- [[Studies/P121 Use of wood-plastic composites in 4D printing technology|Use of wood-plastic composites in 4D printing technology]]
- [[Studies/P119 Wood Warping Composite by 3D Printing|Wood Warping Composite by 3D Printing]]

### Load sharing, confinement and reinforcement in assemblies

- [[Studies/P332 Advancing Earth-Based Construction A Comprehensive Review of Stabilization and Reinforcement Techniques for Adobe and Compressed Earth Blocks|Advancing Earth-Based Construction: A Comprehensive Review of Stabilization and Reinforcement Techniques for Adobe and Compressed Earth Blocks]]
- [[Studies/P205 Co-design of a natural fiber-timber hybrid structural system using dual-robot coreless filament winding|Co-design of a natural fiber-timber hybrid structural system using dual-robot coreless filament winding]]
- [[Studies/P66 Cob Earth-Straw Compressive FEM|Cob Earth-Straw Compressive FEM]]
- [[Studies/R15 Cyclic loading of timber framed earth panels|Cyclic Shear Timber-Rammed Earth]]
- [[Studies/P206 Design and development of natural fiber-timber hybrid beam elements for sustainable construction|Design and development of natural fiber-timber hybrid beam elements for sustainable construction]]
- [[Studies/P52 Dhajji Dewari & Timber-Infill Typologies|Dhajji Dewari & Timber-Infill Typologies]]
- [[Studies/R11 Horizontal Earth|EC5 Shear-Bond in Timber-Earth Slabs]]
- [[Studies/P45 Embedded Frame Filament Winding (ICD ITKE)|Embedded Frame Filament Winding (ICD/ITKE)]]
- [[Studies/P261 Enhanced Resistance to Fire of the Bark-Based Panels Bonded with Clay|Enhanced Resistance to Fire of the Bark-Based Panels Bonded with Clay]]
- [[Studies/P53 European Timbered Masonry Systems|European Timbered Masonry Systems]]
- [[Studies/P219 Experimental Analysis of a Shake Table Test of Timber‐Framed Structures with Stone and Earth Infill|Experimental Analysis of a Shake Table Test of Timber‐Framed Structures with Stone and Earth Infill]]
- [[Studies/R16 Timber inclusions in earth masonry|Experimental analysis of timber inclusions effect on paraseismic behavior of earth masonry walls]]
- [[Studies/P259 Experimental study on traditional timber-concrete hybrid house with different types of roofs using shake table|Experimental study on traditional timber-concrete hybrid house with different types of roofs using shake table]]
- [[Studies/P208 Fibrx Rocking Chair Design and Application of Tailored Timber as an Embedded Frame for Natural Fibre-Reinforced Polymer (NFRP) Coreless Winding|Fibrx Rocking Chair: Design and Application of Tailored Timber as an Embedded Frame for Natural Fibre-Reinforced Polymer (NFRP) Coreless Winding]]
- [[Studies/P56 Gaiola Pombalina Timber Frame Walls|Gaiola Pombalina Timber Frame Walls]]
- [[Studies/P181 Gridshell as Formwork Proof of Concept for a New Technique for Constructing Thin Concrete Shells Supported by Gridshell as Formwork|Gridshell as Formwork: Proof of Concept for a New Technique for Constructing Thin Concrete Shells Supported by Gridshell as Formwork]]
- [[Studies/P58 Hakka Tulou Rammed Earth-Timber Joints|Hakka Tulou Rammed Earth-Timber Joints]]
- [[Studies/P57 Historic Andean Quincha Hybrid Walls|Historic Andean Quincha Hybrid Walls]]
- [[Studies/P241 Horizontal Earth A Novel Perspective on the Shear-Bond between Timber and Earth in Bending-Stressed Components|Horizontal Earth: A Novel Perspective on the Shear-Bond between Timber and Earth in Bending-Stressed Components]]
- [[Studies/P61 HORTUS Circular Timber-Earth Slabs|HORTUS Circular Timber-Earth Slabs]]
- [[Studies/P232 Influence of infill on the cyclic behaviour of traditional half-timbered walls|Influence of infill on the cyclic behaviour of traditional half-timbered walls]]
- [[Studies/P192 Integrating R-funicularity, local stability and inter-panel constraint assessment for discrete timber shell construction design|Integrating R-funicularity, local stability and inter-panel constraint assessment for discrete timber shell construction design]]
- [[Studies/P246 Investigating the effect of various lengths of bamboo straw on the mechanical properties of adobe|Investigating the effect of various lengths of bamboo straw on the mechanical properties of adobe]]
- [[Studies/P243 Mechanical behaviour of rammed earth column A comparison between unreinforced, steel and bamboo reinforced columns|Mechanical behaviour of rammed earth column: A comparison between unreinforced, steel and bamboo reinforced columns]]
- [[Studies/P220 Methodology for the Seismic Assessment of Earthen and Timber Historic Churches. Application to Peruvian Heritage|Methodology for the Seismic Assessment of Earthen and Timber Historic Churches. Application to Peruvian Heritage]]
- [[Studies/P194 Numerical and Theoretical Investigation into the Global Stability Behaviour of Glulam Gridshells Stiffened by Prestressed Cables|Numerical and Theoretical Investigation into the Global Stability Behaviour of Glulam Gridshells Stiffened by Prestressed Cables]]
- [[Studies/P54 Ottoman Hımış Timber-Adobe Frames|Ottoman Hımış Timber-Adobe Frames]]
- [[Studies/R17 Parametric model of the HORTUS floor|Parametric Timber-Earth Slab & Fire Model]]
- [[Studies/P311 Performance Analysis of Wooden Reinforcement in Rammed Earth Walls|Performance Analysis of Wooden Reinforcement in Rammed Earth Walls]]
- [[Studies/P221 Quantitative Contribution of Timber Ring Beams in the Dynamic Response of Adobe Masonry Structures|Quantitative Contribution of Timber Ring Beams in the Dynamic Response of Adobe Masonry Structures]]
- [[Studies/P223 Seismic Behavior of Bahareque Walls Under In-Plane Horizontal Loads|Seismic Behavior of Bahareque Walls Under In-Plane Horizontal Loads]]
- [[Studies/P229 Seismic performance assessment of timber-framed (hımış) structures with different infill materials|Seismic performance assessment of timber-framed (hımış) structures with different infill materials]]
- [[Studies/P55 Seismic Timber-Earth Infill Walls|Seismic Timber-Earth Infill Walls]]
- [[Studies/P218 Structural Behavior of Steel Plate Embedded Hybrid GFRP Shapes|Structural Behavior of Steel Plate Embedded Hybrid GFRP Shapes]]
- [[Studies/P244 Study on Seismic Performance of Rammed Earth Buildings with Bamboo Truss Connecting Longitudinal and Transverse Walls|Study on Seismic Performance of Rammed Earth Buildings with Bamboo Truss Connecting Longitudinal and Transverse Walls]]
- [[Studies/P02 Timber Earth Slab|Timber-Earth Floor Slab (TES, TUM)]]
- [[Studies/P212 Transferring Structural Design Principles from Bamboo to Coreless Filament-Wound Lightweight Composite Trusses|Transferring Structural Design Principles from Bamboo to Coreless Filament-Wound Lightweight Composite Trusses]]
- [[Studies/P231 USAGE OF BAMBOO POWDER AS AN ADDITIVE IN ADOBE BRICKS AND BAMBOO CANES FRAME FOR THE REINFORCEMENT OF ADOBE STRUCTURE|USAGE OF BAMBOO POWDER AS AN ADDITIVE IN ADOBE BRICKS AND BAMBOO CANES FRAME FOR THE REINFORCEMENT OF ADOBE STRUCTURE]]
- [[Studies/P310 Vertical Rods as a Seismic Reinforcement Technique for Rammed Earth Walls An Assessment|Vertical Rods as a Seismic Reinforcement Technique for Rammed Earth Walls: An Assessment]]

### Constituent effects in clay, earth and fibre composites

- [[Studies/P75 3D Printing of Earth-Based Materials|3D Printing of Earth-Based Materials]]
- [[Studies/P289 A Review of the Application Research on Inorganic Clay Minerals Synergising with Bio-Based Flame-Retardant Systems to Enhance Polymer Performance|A Review of the Application Research on Inorganic Clay Minerals Synergising with Bio-Based Flame-Retardant Systems to Enhance Polymer Performance]]
- [[Studies/P292 Acoustical properties of hemp concretes for buildings thermal insulation Application to clay and lime binders|Acoustical properties of hemp concretes for buildings thermal insulation: Application to clay and lime binders]]
- [[Studies/P344 Adobe Blocks Reinforced with Vegetal Fibres Mechanical and Thermal Characterisation|Adobe Blocks Reinforced with Vegetal Fibres: Mechanical and Thermal Characterisation]]
- [[Studies/P80 Alginate Bio-Stabilized Earth 3D Printing|Alginate Bio-Stabilized Earth 3D Printing]]
- [[Studies/P233 An investigation of the thermal properties of hemp and clay monolithic walls|An investigation of the thermal properties of hemp and clay monolithic walls]]
- [[Studies/P288 Bio-Based Stabilization of Natural Soil for Rammed Earth Construction A Review on Mechanical and Water Durability Performance|Bio-Based Stabilization of Natural Soil for Rammed Earth Construction: A Review on Mechanical and Water Durability Performance]]
- [[Studies/P269 Biopolymers impact on hygrothermal properties of rammed earth from material to building scale|Biopolymers impact on hygrothermal properties of rammed earth: from material to building scale]]
- [[Studies/P74 Clay-Sunflower Straw Bio-Composites|Clay-Sunflower/Straw Bio-Composites]]
- [[Studies/P65 Clay-Tannin Geomaterial Ageing|Clay-Tannin Geomaterial Ageing]]
- [[Studies/P10 CobBauge|CobBauge Dual-Density Earth-Fiber]]
- [[Studies/P366 Cocoon 3D Printed Clay Formwork for Concrete Casting|Cocoon: 3D Printed Clay Formwork for Concrete Casting]]
- [[Studies/P363 Composite for additive manufacturing including flax byproducts and quarry fines|Composite for additive manufacturing including flax byproducts and quarry fines]]
- [[Studies/P275 Development of bio-based earth products for healthy and sustainable buildings characterization of microbiological, mechanical and hygrothermal properties|Development of bio-based earth products for healthy and sustainable buildings: characterization of microbiological, mechanical and hygrothermal properties]]
- [[Studies/P337 Earth-Based Building Incorporating Sargassum muticum Seaweed Mechanical and Hygrothermal Performances|Earth-Based Building Incorporating Sargassum muticum Seaweed: Mechanical and Hygrothermal Performances]]
- [[Studies/P340 Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks|Effect of neem (Azadirachta Indica) fibers on mechanical, thermal and durability properties of adobe bricks]]
- [[Studies/P296 Effect of Plant Aggregates on Mechanical Properties of Earth Bricks|Effect of Plant Aggregates on Mechanical Properties of Earth Bricks]]
- [[Studies/P297 Eucalyptus Bark as a Functional Infill in Light Clay Walls|Eucalyptus Bark as a Functional Infill in Light Clay Walls]]
- [[Studies/P367 Evaluating the printability and buildability of earth-based fiber–biopolymer composites for 3D printing applications|Evaluating the printability and buildability of earth-based fiber–biopolymer composites for 3D printing applications]]
- [[Studies/P378 Evaluation of basalt fibers and nanoclays to enhance extrudability and buildability of 3D-printing mortars|Evaluation of basalt fibers and nanoclays to enhance extrudability and buildability of 3D-printing mortars]]
- [[Studies/P293 Experimental assessment of hygrothermal properties of clay – sunflower (helianthus annuus) and rape straw (brassica napus) bio-composites|Experimental assessment of hygrothermal properties of clay – sunflower (helianthus annuus) and rape straw (brassica napus) bio-composites]]
- [[Studies/P364 Fibre-Reinforced Earth-Based 3D Printing A Review of Mechanical Performance and Environmental Sustainability|Fibre-Reinforced Earth-Based 3D Printing: A Review of Mechanical Performance and Environmental Sustainability]]
- [[Studies/P82 Gradient Multimaterial Clay-Fiber AM|Gradient Multimaterial Clay-Fiber AM]]
- [[Studies/P291 Hemp-clay building materials - An investigation on acoustic, thermal and mechanical properties|Hemp-clay building materials - An investigation on acoustic, thermal and mechanical properties]]
- [[Studies/P78 Hemp-Clay Hygric & Thermal Composites|Hemp-Clay Hygric & Thermal Composites]]
- [[Studies/P278 Hygrothermal Behavior of Clay - Sunflower (Helianthus annuus) and Rape Straw (Brassica napus) Plaster Bio-Composites for Building Insulation|Hygrothermal Behavior of Clay - Sunflower (Helianthus annuus) and Rape Straw (Brassica napus) Plaster Bio-Composites for Building Insulation]]
- [[Studies/P358 Leveraging clay formwork 3D printing for reinforced concrete construction|Leveraging clay formwork 3D printing for reinforced concrete construction]]
- [[Studies/P73 Lignosulfonate Clay Deflocculation|Lignosulfonate Clay Deflocculation]]
- [[Studies/P334 Recent Advancements on the Effect of Bio-Stabilisation on the Mechanical and Hygrothermal Properties of Earthen Building Materials|Recent Advancements on the Effect of Bio-Stabilisation on the Mechanical and Hygrothermal Properties of Earthen Building Materials]]
- [[Studies/P376 Rheology characterization of 3D printing mortars with nanoclays and basalt fibers|Rheology characterization of 3D printing mortars with nanoclays and basalt fibers]]
- [[Studies/P77 Robotic 3D Printing System for Cob|Robotic 3D Printing System for Cob]]
- [[Studies/P302 Strengthening mechanisms of clay building materials by starch|Strengthening mechanisms of clay building materials by starch]]
- [[Studies/P79 Tannin Deflocculated Poured Earth|Tannin Deflocculated Poured Earth]]
- [[Studies/P355 Terra Fibrosum Continuous fibers reinforcement system for robotized 3d printing with earth for architecture|Terra Fibrosum: Continuous fibers reinforcement system for robotized 3d printing with earth for architecture.]]
- [[Studies/P380 The Synergistic Effect of Ester-Ether Copolymerization Thixo-Tropic Superplasticizer and Nano-Clay on the Buildability of 3D Printable Cementitious Materials|The Synergistic Effect of Ester-Ether Copolymerization Thixo-Tropic Superplasticizer and Nano-Clay on the Buildability of 3D Printable Cementitious Materials]]
- [[Studies/P304 Thermal Performance of Clay and Millet Waste Compressed Earth Blocks Stabilized with Cement|Thermal Performance of Clay and Millet Waste Compressed Earth Blocks Stabilized with Cement]]
- [[Studies/P294 Thermal Performance of Light Clay Materials A Volume-based Comparison of Hemp and Straw Fibers|Thermal Performance of Light Clay Materials: A Volume-based Comparison of Hemp and Straw Fibers]]
- [[Studies/P301 Towards Functionally Graded Bio-Composites in Additive Manufacturing|Towards Functionally Graded Bio-Composites in Additive Manufacturing]]
- [[Studies/P303 Ultralight Earth Insulation Materials An experimental investigation of temperature-dependent thermal conductivity in four new vernacular bio-based composites|Ultralight Earth Insulation Materials: An experimental investigation of temperature-dependent thermal conductivity in four new vernacular bio-based composites]]
- [[Studies/P281 Unfired Clay-Cork Granules Bricks Reinforced with Natural Stabilizers Thermomechanical Characteristics Assessment|Unfired Clay-Cork Granules Bricks Reinforced with Natural Stabilizers: Thermomechanical Characteristics Assessment]]
- [[Studies/P362 Upscaling earth formworks 3D printing strategies for material optimised reinforced concrete structures|Upscaling earth formworks: 3D printing strategies for material optimised reinforced concrete structures]]
