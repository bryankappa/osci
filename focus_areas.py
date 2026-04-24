"""Hand-curated search queries for each DOE focus area.

Each entry is (code, title, query). The query is a freeform phrase passed to
both arxiv and OSTI. Both APIs do reasonable tokenized relevance ranking on
title+abstract, so we keep it as plain prose rather than boolean syntax.
"""

FOCUS_AREAS = [
    # 1. Advanced Manufacturing
    ("1-A", "Agentic AI-Driven Chemical Manufacturing",
        "agentic AI autonomous agents chemical manufacturing synthesis"),
    ("1-B", "AI-Driven Materials Processing",
        "artificial intelligence materials processing optimization"),
    ("1-C", "AI-Enabled Manufacturing for Extreme Energy Systems",
        "AI manufacturing extreme environment energy systems"),
    ("1-D", "Digitalization of Industrial Processes",
        "digital twin industrial process digitalization"),
    ("1-E", "AI-Enabled Smart Manufacturing",
        "smart manufacturing machine learning industry 4.0"),
    ("1-F", "Energy Material Manufacturing",
        "energy materials manufacturing scale-up"),

    # 2. Biotechnology
    ("2-A", "Biomolecular Science",
        "biomolecular science protein structure function"),
    ("2-B", "Genotype to Phenotype",
        "genotype phenotype prediction machine learning genomics"),
    ("2-C", "Predictive Engineering of Microbial Communities",
        "microbial community engineering predictive modeling"),
    ("2-D", "Bio Design",
        "synthetic biology bio design automation"),
    ("2-E", "AI-Enabled Biological Reaction Engineering Bioreactor",
        "bioreactor design process scale-up bioprocess AI"),

    # 3. Critical Minerals
    ("3-A", "Resource Mapping and Development",
        "critical minerals resource mapping exploration"),
    ("3-B", "AI-Enabled Materials Discovery and Engineering",
        "AI materials discovery critical minerals"),
    ("3-C", "Economic Modeling and Market Analysis",
        "critical minerals supply chain economic modeling"),
    ("3-D", "Extraction and Processing Technologies",
        "rare earth extraction processing hydrometallurgy"),
    ("3-E", "Geological Finders",
        "geological prospecting machine learning mineral deposits"),
    ("3-F", "Mineral Separation Connections",
        "mineral separation selectivity rare earth"),
    ("3-G", "Biological Pathways to Critical Minerals",
        "bioleaching biomining rare earth biorecovery"),

    # 4. Nuclear Energy
    ("4-A", "Accelerated Nuclear Power Plant Design and Licensing",
        "nuclear reactor design licensing AI"),
    ("4-B", "Autonomous Power Plant Operations",
        "autonomous nuclear plant operations control"),
    ("4-C", "AI-Assisted Manufacturing and Construction",
        "nuclear construction manufacturing modular"),
    ("4-D", "Autonomous Research and Development",
        "autonomous laboratory self-driving research"),
    ("4-E", "Accelerated Fuel Cycle Facility Design",
        "nuclear fuel cycle facility design licensing"),
    ("4-F", "AI-Assisted Site Characterization",
        "nuclear site characterization geological survey"),
    ("4-G", "AI-Assisted End Disposition Design",
        "nuclear waste disposal repository design"),
    ("4-H", "AI ML Tools for Legacy Document Review",
        "document classification NLP legacy records nuclear"),

    # 5. Fusion Energy
    ("5-A", "Fusion Structural Materials",
        "fusion reactor structural materials radiation"),
    ("5-B", "Plasma-Facing Materials",
        "plasma facing materials tungsten fusion"),
    ("5-C", "Advancing Confinement Approaches",
        "magnetic confinement fusion tokamak stellarator"),
    ("5-D", "Fuel Cycle and Tritium Processing",
        "tritium processing fusion fuel cycle"),
    ("5-E", "Tritium Breeding Blankets",
        "tritium breeding blanket fusion"),
    ("5-F", "Fusion Plant Engineering and System Integration",
        "fusion power plant engineering system integration"),
    ("5-G", "Plasma Science and Technology",
        "plasma physics machine learning fusion"),

    # 6. Nuclear Restoration
    ("6-A", "EM AI Roadmap Implementation",
        "environmental management nuclear decommissioning AI"),
    ("6-B", "Scale-Bridging AI Foundation Model",
        "foundation model multi-scale physics simulation"),
    ("6-C", "Treatment Process Optimization",
        "radioactive waste treatment process optimization"),

    # 7. Quantum Algorithms
    ("7-A", "Application-aware Error Correction",
        "quantum error correction application aware"),
    ("7-B", "Computational Tools for Fault Tolerant Quantum",
        "fault tolerant quantum computing compilation"),
    ("7-C", "Hybrid Quantum-Classical Optimization",
        "variational quantum algorithm hybrid classical"),
    ("7-D", "Quantum Algorithms for Nonlinear Plasma Physics",
        "quantum algorithm nonlinear plasma"),
    ("7-E", "Quantum Advantage for Nuclear and Hadronic Systems",
        "quantum simulation lattice QCD nuclear"),

    # 8. Quantum Systems
    ("8-A", "AI for Quantum Systems Design",
        "machine learning quantum device design"),
    ("8-B", "AI for Control of Quantum System",
        "reinforcement learning quantum control"),
    ("8-C", "AI for Quantum Imaging and Sensing",
        "quantum sensing imaging machine learning"),
    ("8-D", "AI for Quantum Computing and Networking",
        "quantum networking machine learning"),

    # 9. Microelectronics
    ("9-A", "Angstrom Scale Microelectronics Manufacturing",
        "sub-nanometer transistor semiconductor fabrication"),
    ("9-B", "Non-von Neumann Computing Materials",
        "in-memory computing non-von-neumann architecture"),
    ("9-C", "AI-Driven Architecture Design",
        "AI chip architecture design automation EDA"),
    ("9-D", "3D Non-Volatile Compute-in-Memory",
        "3D compute in memory non-volatile"),
    ("9-E", "Physics-Based Circuit Design Simulation",
        "circuit simulation TCAD physics based"),
    ("9-F", "Microelectronics in Harsh Environments",
        "radiation hardened electronics harsh environment"),
    ("9-G", "Plasma-Enabled Microelectronics Manufacturing",
        "plasma etching deposition semiconductor manufacturing"),
    ("9-H", "Power Electronics and Communication Networks",
        "wide bandgap power electronics GaN SiC"),
    ("9-I", "Low-temperature Electronics",
        "cryogenic electronics low temperature sensors"),
    ("9-J", "Neuromorphic Computing Hardware Integration",
        "neuromorphic hardware integration connectivity"),

    # 10. Data Centers
    ("10-A", "Data Center Load Flexibility",
        "data center demand response grid flexibility"),
    ("10-B", "Data Center Thermal Management",
        "data center cooling thermal management liquid"),

    # 11. Autonomous Labs
    ("11-A", "Advanced Robotics for Laboratory",
        "laboratory robotics autonomous experimentation"),
    ("11-B", "AIOps AI for Network Operations",
        "AIOps network operations anomaly detection"),
    ("11-C", "AI-Accelerated Science Correlation to Understanding",
        "AI scientific discovery causal inference"),
    ("11-D", "AI-Enabled Diagnostics and Remote Handling",
        "remote handling teleoperation diagnostics"),
    ("11-E", "Neuromorphic Embodied Physical AI",
        "neuromorphic embodied robot circuit"),

    # 12. Materials with Predictable Functionality
    ("12-A", "Functional to Quantum Materials",
        "quantum materials topological correlated electron"),
    ("12-B", "Structural Materials Design",
        "structural alloy high entropy design"),
    ("12-C", "Biomolecular Materials",
        "biomolecular materials self assembly"),
    ("12-D", "Plasma-Facing Materials Design",
        "plasma facing materials design fusion"),
    ("12-F", "AI-Enabled Materials Discovery",
        "materials discovery generative AI high throughput"),
    ("12-G", "Electrochemical Catalyst Discovery",
        "electrocatalyst discovery hydrogen CO2 reduction"),

    # 13. Particle Accelerators
    ("13-A", "AI-driven Accelerator Facilities",
        "particle accelerator machine learning control"),
    ("13-B", "Digital Twins for Fusion Systems",
        "digital twin fusion actuator control"),

    # 14. Physics Quarks to Cosmos
    ("14-A", "Foundation Models Particle Physics Cosmology",
        "foundation model high energy physics cosmology"),
    ("14-B", "AI Accelerated DUNE Science",
        "DUNE neutrino machine learning"),
    ("14-C", "Expedited Discovery Petabyte Datasets",
        "petabyte scale physics data analysis ML"),

    # 15. Water for Energy
    ("15-A", "Cloud Microphysics and Atmospheric Turbulence",
        "cloud microphysics atmospheric turbulence simulation"),
    ("15-B", "Water and Energy",
        "water energy nexus modeling"),
    ("15-C", "Weeks to Years Prediction",
        "subseasonal seasonal climate prediction"),

    # 16. Grid
    ("16-A", "Grid Modeling and Analysis",
        "power grid modeling analysis machine learning"),
    ("16-B", "Grid Operations Optimization",
        "grid operations optimization unit commitment"),
    ("16-C", "Grid Uncertainty Quantification",
        "uncertainty quantification power system"),

    # 17. Subsurface Energy
    ("17-A", "Chemical Hydrologic Transport Subsurface",
        "subsurface reactive transport hydrology"),
    ("17-B", "Evolution of Fractures in Upper Crust",
        "fracture propagation upper crust subsurface"),
    ("17-C", "Control of Subsurface Fractures",
        "hydraulic fracturing fracture control subsurface"),

    # 18. HPC Code
    ("18-A", "AI-Driven Code Porting and Optimization",
        "code porting GPU optimization AI LLM"),
    ("18-B", "Automated Scientific Problem-to-Code Generation",
        "code generation LLM scientific software"),
    ("18-C", "Neuro-Symbolic Agents for Code Development",
        "neuro-symbolic program synthesis code"),
    ("18-D", "Performance Prediction and Feedback Loops",
        "HPC performance prediction modeling"),
    ("18-E", "Trustworthy AI for Scientific Software",
        "trustworthy AI scientific software verification"),
    ("18-F", "Multi-Modal Data Integration for Code",
        "multi-modal code understanding program analysis"),
    ("18-G", "Partnerships for HPC AI",
        "HPC AI co-design exascale"),

    # 19. AI Scientific Reasoning
    ("19-A", "Trustworthy Mathematical Symbolic Reasoning",
        "mathematical reasoning symbolic LLM theorem proving"),
    ("19-B", "Hypothesis Generation from Multi-Modal Data",
        "hypothesis generation LLM scientific discovery"),
    ("19-C", "Composable Modular Foundation Models",
        "modular composable foundation model mixture experts"),

    # 20. Cybersecurity for AI
    ("20-A", "AI Adversarial Robustness",
        "adversarial robustness machine learning defense"),
    ("20-B", "Data Provenance and Integrity",
        "data provenance integrity verification ML"),
    ("20-C", "Real-Time Attack Detection for AI Models",
        "attack detection machine learning model"),

    # 21. Fluid Flow
    ("21-A", "Physics-Informed AI for Flow Modeling",
        "physics informed neural network fluid flow"),
    ("21-B", "AI-Driven Flow Design and Control",
        "AI flow control turbomachinery design"),
    ("21-C", "Data-Driven Operational Intelligence Flow",
        "data driven fluid system operational health monitoring"),
]

assert len({code for code, _, _ in FOCUS_AREAS}) == len(FOCUS_AREAS), "duplicate codes"
