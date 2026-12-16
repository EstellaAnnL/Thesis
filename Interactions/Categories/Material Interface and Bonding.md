# Material Interface & Bonding

[[Interactions/Material Interaction & Temporal Behaviour]]

Adhesion, friction, interlocking, bond, shear transfer, slip, cracking and delamination at or near an interface. Contextual structural benchmarks are identified by their evidence scope.

## Classified projects and research

| Record | Evidence | What it contributes |
| --- | --- | --- |
| [[Studies/P03 TerraTimber\|P03 TerraTimber]] | Prototype | Geometric interlocking and friction organise load transfer and disassembly in the reclaimed assembly. **Extraction:** Friction and geometric interlocking in the reclaimed assembly. |
| [[Studies/P04 HORTUS\|P04 HORTUS]] | Built project | The floor transfers load through bearing between earth arches and timber. The technical account does not isolate bond strength. **Extraction:** Drying history and bearing of the earthen arches in the built project. |
| [[Studies/P05 ReGrow Willow\|P05 ReGrow Willow]] | Prototype | The willow network retains earth infill. Fit depends on how irregular rods meet the deposited earth. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | Prototype and slip tests | Continuous fibre, reclaimed timber and clay contribute different parts of the beam assembly and slip response. **Extraction:** Fibre winding and clay application with slip investigated in the hybrid beam. |
| [[Studies/P16 Timber × Earth Capsule Floor\|P16 Timber × Earth Capsule Floor]] | Prototype | Dry joints and geometry retain the infill and allow demounting. |
| [[Studies/P18 Bond behaviour of wood reinforcement in a clay matrix\|P18 Bond behaviour of wood reinforcement in a clay matrix]] | Direct experiment | Pull-out in profiled wood rods separates rod slip and matrix cracking. **Extraction:** Profiled wood rod pull-out, slip and matrix splitting. |
| [[Studies/P19 Controlled shaping through clay shrinkage\|P19 Controlled shaping through clay shrinkage]] | Analogue | Clay adhesion to a carrier helps convert shrinkage into curvature. **Extraction:** Drying clay changes curvature through adhesion to a carrier. |
| [[Studies/P20 Natural cavity filling in timber\|P20 Natural cavity filling in timber]] | Repair tests | Filler selection and dimensional compatibility inform timber cavity repair. The mortar coupons do not measure timber adhesion. **Extraction:** Unrestrained mortar shrinkage and vapour resistance in the timber repair study. |
| [[Studies/P21 Development of clay-composite plasters\|P21 Development of clay-composite plasters]] | Formulation tests | Adhesion and shrinkage help screen clay plasters on the reported substrates. **Extraction:** Shrinkage and adhesion measurements across plaster formulations. |
| [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | Direct experiment | Push-out and floor tests compare connector stiffness, connection slip and composite load transfer. **Extraction:** Measured small-scale slip modulus and full-scale deflection. Study R11 reuses these mechanical measurements. |
| [[Studies/R02 Decay in Spanish half-timbered walls\|R02 Decay in Spanish half-timbered walls]] | Contextual | Visible frame–infill separation in a mixed-infill survey. |
| [[Studies/R11 Horizontal Earth\|R11 Horizontal Earth]] | Direct | Connector shear and a nonlinear slab model. The push-out and prototype evidence is shared with Study P26. |
| [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] | Direct | Geometric interlocks and residual drying gaps around timber connections. |
| [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Direct | Slip and energy dissipation under imposed mechanical cycles. |
| [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] | Direct | Frame confinement and load transfer under monotonic in-plane loading. |
| [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Direct | Confinement and damage redistribution under cyclic in-plane loading. |
| [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]] | Direct | Shrinkage control and connection geometry in prefabricated wall panels. |

## How is force transferred across the interface?

| Project or study | Related research | What to compare |
| --- | --- | --- |
| [[Studies/P03 TerraTimber\|P03 TerraTimber]] and [[Studies/P16 Timber × Earth Capsule Floor\|P16 Timber × Earth Capsule Floor]] | [[Studies/R11 Horizontal Earth\|R11 Horizontal Earth]] and [[Studies/R13 Cyclic loading of rammed earth and timber joints\|R13 Cyclic loading of rammed earth and timber joints]] | Compare interlocking and demountable details with measured connector slip. Record connection stiffness and residual slip separately. |
| [[Studies/P12 Embraced Wood\|P12 Embraced Wood]] | [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] | Compare slip in fibre-wrapped timber–clay beams with gaps after drying around geometric timber connectors. Record the location and mechanism of movement. |
| [[Studies/P18 Bond behaviour of wood reinforcement in a clay matrix\|P18 Bond behaviour of wood reinforcement in a clay matrix]] | [[Studies/R12 Connections in timber and earth construction\|R12 Connections in timber and earth construction]] and [[Studies/R18 Fachwerk neu gedacht\|R18 Fachwerk neu gedacht]] | Use profiled rod pull-out tests to frame questions about interlock geometry and loss of contact in timber–earth joints. Record pull-out, splitting and gaps separately. |
| [[Studies/P04 HORTUS\|P04 HORTUS]] and [[Studies/P26 Structural behaviour of timber and earth\|P26 Structural behaviour of timber and earth]] | [[Studies/R14 Monotonic loading of timber framed earth panels\|R14 Monotonic loading of timber framed earth panels]] and [[Studies/R15 Cyclic loading of timber framed earth panels\|R15 Cyclic loading of timber framed earth panels]] | Compare bearing in HORTUS, connector slip in slab tests and load transfer through panel perimeter frames. Follow the load path for each assembly. |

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
- [[Studies/R20 Robotic Reversible Timber Beam#Animated deck case match|Robotic Reversible Timber Beam]]. How could feedback-driven fabrication account for the behaviour of multiple interacting materials?

## Radial literature and project records

These links are topic matches based on the deck’s titles and annotations, including methodological and single-material comparators. See the study for the material system and evidence scope. The four highlighted cases are listed in the preceding section. A record can appear in several categories.

### Timber joinery, insertion and fastening

- [[Studies/P169 A Collaborative Workflow to Automate the Design, Analysis, and Construction of Integrally-Attached Timber Plate Structures|A Collaborative Workflow to Automate the Design, Analysis, and Construction of Integrally-Attached Timber Plate Structures]]
- [[Studies/P104 A comprehensive review on structural behavior and mechanical performance of traditional timber joints in Patan durbar square|A comprehensive review on structural behavior and mechanical performance of traditional timber joints in Patan durbar square]]
- [[Studies/P175 A Curved Mortise-Tenon Timber Joint for Robotic Non-sequential Assembly with Reinforcement Learning|A Curved Mortise-Tenon Timber Joint for Robotic Non-sequential Assembly with Reinforcement Learning]]
- [[Studies/P92 Adapting Medieval Heavy Timber Joinery for Modern Circular Mass Timber Construction|Adapting Medieval Heavy Timber Joinery for Modern Circular Mass Timber Construction]]
- [[Studies/P182 Aluminium nodes for timber gridshells Parametric detailing of node principles|Aluminium nodes for timber gridshells: Parametric detailing of node principles]]
- [[Studies/P167 An integrated design tool for timber plate structures to generate joints geometry, fabrication toolpath, and robot trajectories|An integrated design tool for timber plate structures to generate joints geometry, fabrication toolpath, and robot trajectories]]
- [[Studies/P91 Analytical framework for predicting stiffness in single wooden dowel timber-to-timber connections|Analytical framework for predicting stiffness in single wooden dowel timber-to-timber connections]]
- [[Studies/P100 Application of Modern Wood Product Glulam in Timber Frame With Tenon-Mortise Joints and Its Structural Behavior|Application of Modern Wood Product Glulam in Timber Frame With Tenon-Mortise Joints and Its Structural Behavior]]
- [[Studies/P393 Automated Screw-Fastened Assembly of Layered Timber Arch-Shells Construction-Phase LCA and Performance Validation|Automated Screw-Fastened Assembly of Layered Timber Arch-Shells: Construction-Phase LCA and Performance Validation]]
- [[Studies/P159 Automatic Assembly of Jointed Timber Structure using Distributed Robotic Clamps|Automatic Assembly of Jointed Timber Structure using Distributed Robotic Clamps]]
- [[Studies/P41 BUGA Wood Pavilion (ABxM)|BUGA Wood Pavilion (ABxM)]]
- [[Studies/P172 Connecting Timber Sheet Materials to Create a Self-Supporting Structure using Robotic Fabrication and Computational Tools|Connecting Timber Sheet Materials to Create a Self-Supporting Structure using Robotic Fabrication and Computational Tools]]
- [[Studies/P173 Design considerations for robotically assembled through-tenon timber joints|Design considerations for robotically assembled through-tenon timber joints]]
- [[Studies/P106 Design for adaptability, disassembly and reuse – A review of reversible timber connection systems|Design for adaptability, disassembly and reuse – A review of reversible timber connection systems]]
- [[Studies/P157 Design, simulation and robotic assembly of reversible timber structures|Design, simulation and robotic assembly of reversible timber structures]]
- [[Studies/P193 Development of a new connection system for reticulated shell structures using parametric modeling and digital fabrication|Development of a new connection system for reticulated shell structures using parametric modeling and digital fabrication.]]
- [[Studies/P95 Effect of Diameter and Number of Bolts on the Rotation Stiffness of Beam-to-Column Timber Joints|Effect of Diameter and Number of Bolts on the Rotation Stiffness of Beam-to-Column Timber Joints]]
- [[Studies/P97 Experimental and analytical investigation on timber connections with beech, birch and laminated densified wooden dowels|Experimental and analytical investigation on timber connections with beech, birch and laminated densified wooden dowels]]
- [[Studies/P98 From timeless Japanese wood joinery to advanced ceramic joint interlocking|From timeless Japanese wood joinery to advanced ceramic joint interlocking]]
- [[Studies/P44 Hygroscopic Swelling Timber Joinery|Hygroscopic Swelling Timber Joinery]]
- [[Studies/P170 INTEGRATED DIGITAL DESIGN AND FABRICATION STRATEGIES FOR COMPLEX STRUCTURES RE-EXPERIENCING WOOD JOINERY IN ARCHITECTURE|INTEGRATED DIGITAL DESIGN AND FABRICATION STRATEGIES FOR COMPLEX STRUCTURES: RE-EXPERIENCING WOOD JOINERY IN ARCHITECTURE]]
- [[Studies/P35 Landesgartenschau Exhibition Hall|Landesgartenschau Exhibition Hall]]
- [[Studies/P51 LASER Multi-Robot Timber Scheduling|LASER Multi-Robot Timber Scheduling]]
- [[Studies/P46 Laser-Scanned Raw-Wood Robotics|Laser-Scanned Raw-Wood Robotics]]
- [[Studies/P154 Learning Diffusion Policies for Robotic Manipulation of Timber Joinery under Fabrication Uncertainty|Learning Diffusion Policies for Robotic Manipulation of Timber Joinery under Fabrication Uncertainty]]
- [[Studies/P89 Mortise-and-tenon joinery for modern timber construction Quantifying the embodied carbon of an alternative structural connection|Mortise-and-tenon joinery for modern timber construction: Quantifying the embodied carbon of an alternative structural connection]]
- [[Studies/P30 Nuki Timber Joinery Stiffness|Nuki Timber Joinery Stiffness]]
- [[Studies/P161 PLASTIC DESIGN OF BESPOKE INTERLOCKING TIMBER-TO-TIMBER CONNECTIONS FOR ROBOTIC ASSEMBLY|PLASTIC DESIGN OF BESPOKE INTERLOCKING TIMBER-TO-TIMBER CONNECTIONS FOR ROBOTIC ASSEMBLY]]
- [[Studies/P47 RL Robotic Timber Joint Assembly|RL Robotic Timber Joint Assembly]]
- [[Studies/P93 Robotic Assembly of Modular Multi-Storey Timber-Only Frame Structures Using Traditional Wood Joinery|Robotic Assembly of Modular Multi-Storey Timber-Only Frame Structures Using Traditional Wood Joinery]]
- [[Studies/P407 Robotic Connections Customisable Joints for Timber Construction|Robotic Connections: Customisable Joints for Timber Construction]]
- [[Studies/P96 Structural and Functional-Symbolic Roles of Traditional Malay Tanggam Joinery in Sustainable Timber Construction A Case Study in Peninsular Malaysia|Structural and Functional-Symbolic Roles of Traditional Malay Tanggam Joinery in Sustainable Timber Construction: A Case Study in Peninsular Malaysia]]
- [[Studies/P88 Structural Characterization of Traditional Moment-Resisting Timber Joinery|Structural Characterization of Traditional Moment-Resisting Timber Joinery]]
- [[Studies/P99 Temperature-based stiffness identification of que-Ti’s in a historic Tibetan timber building|Temperature-based stiffness identification of que-Ti’s in a historic Tibetan timber building]]
- [[Studies/P94 The effect of natural and extreme weathering on the mechanical properties of structural timber mortise and tenon joints|The effect of natural and extreme weathering on the mechanical properties of structural timber mortise and tenon joints]]
- [[Studies/P101 The End of Disposable Furniture Modern Engineering and Japanese Joinery for the Premium Nomad|The End of Disposable Furniture Modern Engineering and Japanese Joinery for the Premium Nomad]]
- [[Studies/P201 The migrating walls Continuously reconfigurable interlocking modular discrete structures assembled by mobile robots|The migrating walls: Continuously reconfigurable interlocking modular discrete structures assembled by mobile robots]]
- [[Studies/P90 Timber joinery in modern construction Mechanical behavior of wood-wood connections|Timber joinery in modern construction: Mechanical behavior of wood-wood connections]]
- [[Studies/P408 Toward Cost-Effective Timber Shell Structures through the Integration of Computational Design, Digital Fabrication, and Mechanical Integral ‘Half-Lap’ Joints|Toward Cost-Effective Timber Shell Structures through the Integration of Computational Design, Digital Fabrication, and Mechanical Integral ‘Half-Lap’ Joints]]
- [[Studies/P153 Workflow for a Timber Joinery Robotics|Workflow for a Timber Joinery Robotics]]

### Load transfer and separation in earth and hybrid assemblies

- [[Studies/R15 Cyclic loading of timber framed earth panels|Cyclic Shear Timber-Rammed Earth]]
- [[Studies/P52 Dhajji Dewari & Timber-Infill Typologies|Dhajji Dewari & Timber-Infill Typologies]]
- [[Studies/R11 Horizontal Earth|EC5 Shear-Bond in Timber-Earth Slabs]]
- [[Studies/P53 European Timbered Masonry Systems|European Timbered Masonry Systems]]
- [[Studies/P219 Experimental Analysis of a Shake Table Test of Timber‐Framed Structures with Stone and Earth Infill|Experimental Analysis of a Shake Table Test of Timber‐Framed Structures with Stone and Earth Infill]]
- [[Studies/R16 Timber inclusions in earth masonry|Experimental analysis of timber inclusions effect on paraseismic behavior of earth masonry walls]]
- [[Studies/P222 Experimental and numerical evaluation of friction behaviour between hardwood timber and brick masonry in earth mortar cyclic triplet shear test and pull-out test|Experimental and numerical evaluation of friction behaviour between hardwood timber and brick masonry in earth mortar: cyclic triplet shear test and pull-out test]]
- [[Studies/P384 Feasibility of Collaborative Robot-Assisted Wall Laying Using Interlocking Compressed Earth Blocks|Feasibility of Collaborative Robot-Assisted Wall Laying Using Interlocking Compressed Earth Blocks]]
- [[Studies/P56 Gaiola Pombalina Timber Frame Walls|Gaiola Pombalina Timber Frame Walls]]
- [[Studies/P58 Hakka Tulou Rammed Earth-Timber Joints|Hakka Tulou Rammed Earth-Timber Joints]]
- [[Studies/P57 Historic Andean Quincha Hybrid Walls|Historic Andean Quincha Hybrid Walls]]
- [[Studies/P241 Horizontal Earth A Novel Perspective on the Shear-Bond between Timber and Earth in Bending-Stressed Components|Horizontal Earth: A Novel Perspective on the Shear-Bond between Timber and Earth in Bending-Stressed Components]]
- [[Studies/P61 HORTUS Circular Timber-Earth Slabs|HORTUS Circular Timber-Earth Slabs]]
- [[Studies/P306 In-Plane Cyclic Shear Performance of Interlocking Compressed Earth Block Walls|In-Plane Cyclic Shear Performance of Interlocking Compressed Earth Block Walls]]
- [[Studies/P314 In-Plane Shear Resistance between the Rammed Earth Blocks with Simple Interventions Experimentation and Finite Element Study|In-Plane Shear Resistance between the Rammed Earth Blocks with Simple Interventions: Experimentation and Finite Element Study]]
- [[Studies/P232 Influence of infill on the cyclic behaviour of traditional half-timbered walls|Influence of infill on the cyclic behaviour of traditional half-timbered walls]]
- [[Studies/P54 Ottoman Hımış Timber-Adobe Frames|Ottoman Hımış Timber-Adobe Frames]]
- [[Studies/P226 Portugal’s Wattle and Daub Constructive Legacy|Portugal’s Wattle and Daub Constructive Legacy]]
- [[Studies/P223 Seismic Behavior of Bahareque Walls Under In-Plane Horizontal Loads|Seismic Behavior of Bahareque Walls Under In-Plane Horizontal Loads]]
- [[Studies/P229 Seismic performance assessment of timber-framed (hımış) structures with different infill materials|Seismic performance assessment of timber-framed (hımış) structures with different infill materials]]
- [[Studies/P55 Seismic Timber-Earth Infill Walls|Seismic Timber-Earth Infill Walls]]
- [[Studies/P244 Study on Seismic Performance of Rammed Earth Buildings with Bamboo Truss Connecting Longitudinal and Transverse Walls|Study on Seismic Performance of Rammed Earth Buildings with Bamboo Truss Connecting Longitudinal and Transverse Walls]]
- [[Studies/P02 Timber Earth Slab|Timber-Earth Floor Slab (TES, TUM)]]
- [[Studies/R04 Wattle and daub review|Wattle & Daub Mechanics & Durability]]

### Fracture, embedded reinforcement and bonded composites

- [[Studies/P261 Enhanced Resistance to Fire of the Bark-Based Panels Bonded with Clay|Enhanced Resistance to Fire of the Bark-Based Panels Bonded with Clay]]
- [[Studies/P134 Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition|Finite-element-based prediction of moisture-induced crack patterns for cross sections of solid wood and glued laminated timber exposed to a realistic climate condition]]
- [[Studies/P38 Moisture-Dependent CZM Fracture in Wood|Moisture-Dependent CZM Fracture in Wood]]
- [[Studies/P144 Numerical tools for moisture-stress and fracture analysis of timber structures|Numerical tools for moisture-stress and fracture analysis of timber structures]]
- [[Studies/P218 Structural Behavior of Steel Plate Embedded Hybrid GFRP Shapes|Structural Behavior of Steel Plate Embedded Hybrid GFRP Shapes]]
