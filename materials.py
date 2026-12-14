MATERIAL_PROPERTIES = {
    # PURE METALS
    "iron": {"cat": "pure_metals", "ts": [200, 540], "e": [196, 210], "cte": [11.8, 12.5], "den": [7.87, 7.87], "q": 280, "melt": 1538, "creep_A": 1e-4, "n": 4.0},
    "aluminum": {"cat": "pure_metals", "ts": [40, 90], "e": [68, 71], "cte": [23.1, 23.1], "den": [2.70, 2.70], "q": 142, "melt": 660, "creep_A": 5e-4, "n": 4.5},
    "copper": {"cat": "pure_metals", "ts": [200, 250], "e": [110, 130], "cte": [16.5, 17.0], "den": [8.96, 8.96], "q": 197, "melt": 1085, "creep_A": 1e-4, "n": 4.8},
    "nickel": {"cat": "pure_metals", "ts": [310, 380], "e": [200, 210], "cte": [13.4, 13.4], "den": [8.91, 8.91], "q": 284, "melt": 1455, "creep_A": 5e-5, "n": 4.0},
    "titanium": {"cat": "pure_metals", "ts": [240, 370], "e": [100, 116], "cte": [8.6, 8.6], "den": [4.51, 4.51], "q": 250, "melt": 1668, "creep_A": 8e-5, "n": 4.0},
    "zinc": {"cat": "pure_metals", "ts": [100, 130], "e": [100, 108], "cte": [30.2, 30.2], "den": [7.13, 7.13], "q": 90, "melt": 419, "creep_A": 1e-3, "n": 3.0},
    "lead": {"cat": "pure_metals", "ts": [12, 20], "e": [16, 18], "cte": [28.9, 28.9], "den": [11.35, 11.35], "q": 100, "melt": 327, "creep_A": 5e-3, "n": 5.0}, 
    "magnesium": {"cat": "pure_metals", "ts": [86, 186], "e": [43, 46], "cte": [26.0, 26.0], "den": [1.74, 1.74], "q": 135, "melt": 650, "creep_A": 8e-4, "n": 4.0},
    "tungsten": {"cat": "pure_metals", "ts": [980, 2000], "e": [390, 410], "cte": [4.5, 4.5], "den": [19.3, 19.3], "q": 500, "melt": 3422, "creep_A": 1e-7, "n": 3.0}, 
    "molybdenum": {"cat": "pure_metals", "ts": [550, 700], "e": [329, 329], "cte": [5.1, 5.1], "den": [10.2, 10.2], "q": 400, "melt": 2623, "creep_A": 5e-6, "n": 3.5},
    "cobalt": {"cat": "pure_metals", "ts": [230, 280], "e": [206, 211], "cte": [13.0, 13.0], "den": [8.9, 8.9], "q": 270, "melt": 1495, "creep_A": 8e-5, "n": 4.0},
    "silver": {"cat": "pure_metals", "ts": [125, 165], "e": [76, 83], "cte": [18.9, 18.9], "den": [10.5, 10.5], "q": 180, "melt": 961, "creep_A": 2e-4, "n": 4.5},
    "gold": {"cat": "pure_metals", "ts": [100, 130], "e": [76, 81], "cte": [14.2, 14.2], "den": [19.3, 19.3], "q": 170, "melt": 1064, "creep_A": 3e-4, "n": 4.5},
    "platinum": {"cat": "pure_metals", "ts": [120, 240], "e": [168, 172], "cte": [8.8, 8.8], "den": [21.4, 21.4], "q": 280, "melt": 1768, "creep_A": 5e-5, "n": 4.0},
    "chromium": {"cat": "pure_metals", "ts": [300, 400], "e": [248, 280], "cte": [6.2, 6.2], "den": [7.19, 7.19], "q": 320, "melt": 1907, "creep_A": 2e-5, "n": 3.5},
    
    # STEEL FAMILIES
    "carbon_steel": {"cat": "steel_alloys", "ts": [350, 500], "e": [200, 210], "cte": [11.7, 12.1], "den": [7.85, 7.85], "q": 280, "melt": 1450, "creep_A": 1e-4, "n": 4.0},
    "high_carbon_steel": {"cat": "steel_alloys", "ts": [600, 1000], "e": [200, 210], "cte": [11.7, 12.1], "den": [7.85, 7.85], "q": 290, "melt": 1400, "creep_A": 5e-5, "n": 4.0},
    "ss304": {"cat": "steel_alloys", "ts": [515, 750], "e": [193, 200], "cte": [17.2, 17.2], "den": [7.93, 7.93], "q": 300, "melt": 1400, "creep_A": 4e-5, "n": 4.0},
    "ss316": {"cat": "steel_alloys", "ts": [485, 620], "e": [193, 193], "cte": [15.9, 16.0], "den": [7.99, 7.99], "q": 300, "melt": 1380, "creep_A": 3e-5, "n": 4.0},
    "ss410": {"cat": "steel_alloys", "ts": [480, 760], "e": [200, 200], "cte": [9.9, 11.0], "den": [7.75, 7.75], "q": 300, "melt": 1480, "creep_A": 4e-5, "n": 4.0},
    "tool_steel_h13": {"cat": "steel_alloys", "ts": [1200, 1500], "e": [207, 207], "cte": [10.4, 11.0], "den": [7.76, 7.76], "q": 350, "melt": 1420, "creep_A": 1e-5, "n": 3.5},
    "maraging_steel": {"cat": "steel_alloys", "ts": [1400, 2100], "e": [190, 190], "cte": [10.0, 11.0], "den": [8.0, 8.0], "q": 350, "melt": 1450, "creep_A": 8e-6, "n": 3.5},
    "dual_phase_steel": {"cat": "steel_alloys", "ts": [780, 900], "e": [206, 206], "cte": [11.5, 12.5], "den": [7.85, 7.85], "q": 300, "melt": 1450, "creep_A": 2e-5, "n": 4.0},

    # ALUMINUM ALLOYS
    "al_2024_t3": {"cat": "aluminum_alloys", "ts": [470, 485], "e": [72, 73], "cte": [23.2, 23.2], "den": [2.78, 2.78], "q": 140, "melt": 638, "creep_A": 2e-4, "n": 4.5},
    "al_6061_t6": {"cat": "aluminum_alloys", "ts": [270, 310], "e": [68, 70], "cte": [23.6, 23.6], "den": [2.70, 2.70], "q": 140, "melt": 650, "creep_A": 3e-4, "n": 4.5},
    "al_7075_t6": {"cat": "aluminum_alloys", "ts": [503, 572], "e": [71, 73], "cte": [23.6, 23.6], "den": [2.81, 2.81], "q": 140, "melt": 635, "creep_A": 2e-4, "n": 4.5},
    "al_5052_h32": {"cat": "aluminum_alloys", "ts": [228, 283], "e": [70, 70], "cte": [23.8, 23.8], "den": [2.68, 2.68], "q": 140, "melt": 650, "creep_A": 4e-4, "n": 4.5},
    "cast_al_a380": {"cat": "aluminum_alloys", "ts": [317, 317], "e": [71, 71], "cte": [22.0, 22.0], "den": [2.74, 2.74], "q": 140, "melt": 566, "creep_A": 3e-4, "n": 4.5},

    # TITANIUM ALLOYS
    "ti_6al_4v": {"cat": "titanium_alloys", "ts": [930, 1000], "e": [110, 114], "cte": [8.6, 9.0], "den": [4.43, 4.43], "q": 250, "melt": 1660, "creep_A": 4e-5, "n": 4.0},
    "ti_6al_2sn_4zr_2mo": {"cat": "titanium_alloys", "ts": [900, 1000], "e": [112, 112], "cte": [8.6, 9.0], "den": [4.54, 4.54], "q": 280, "melt": 1700, "creep_A": 2e-5, "n": 4.0},
    "ti_3al_2_5v": {"cat": "titanium_alloys", "ts": [620, 690], "e": [105, 105], "cte": [8.8, 9.2], "den": [4.48, 4.48], "q": 240, "melt": 1650, "creep_A": 5e-5, "n": 4.0},

    # COPPER ALLOYS
    "bronze_c932": {"cat": "copper_alloys", "ts": [220, 310], "e": [100, 110], "cte": [18.0, 18.0], "den": [8.93, 8.93], "q": 190, "melt": 1000, "creep_A": 1e-4, "n": 4.5},
    "brass_c260": {"cat": "copper_alloys", "ts": [300, 530], "e": [110, 110], "cte": [19.9, 19.9], "den": [8.53, 8.53], "q": 190, "melt": 954, "creep_A": 8e-5, "n": 4.5},
    "brass_c360": {"cat": "copper_alloys", "ts": [340, 490], "e": [97, 97], "cte": [20.5, 20.5], "den": [8.50, 8.50], "q": 190, "melt": 885, "creep_A": 1e-4, "n": 4.5},
    "cupronickel_70_30": {"cat": "copper_alloys", "ts": [340, 480], "e": [152, 152], "cte": [16.2, 16.2], "den": [8.95, 8.95], "q": 220, "melt": 1240, "creep_A": 5e-5, "n": 4.0},

    # NICKEL ALLOYS
    "inconel_625": {"cat": "nickel_alloys", "ts": [760, 1000], "e": [205, 210], "cte": [12.8, 12.8], "den": [8.44, 8.44], "q": 350, "melt": 1350, "creep_A": 5e-6, "n": 3.5},
    "inconel_718": {"cat": "nickel_alloys", "ts": [1240, 1520], "e": [200, 200], "cte": [13.0, 13.0], "den": [8.19, 8.19], "q": 350, "melt": 1336, "creep_A": 2e-6, "n": 3.5},
    "hastelloy_c276": {"cat": "nickel_alloys", "ts": [690, 790], "e": [205, 205], "cte": [11.2, 11.2], "den": [8.89, 8.89], "q": 330, "melt": 1370, "creep_A": 8e-6, "n": 3.5},
    "monel_400": {"cat": "nickel_alloys", "ts": [480, 550], "e": [179, 179], "cte": [13.9, 13.9], "den": [8.80, 8.80], "q": 300, "melt": 1350, "creep_A": 2e-5, "n": 4.0},

    # MAGNESIUM ALLOYS
    "az31b_h24": {"cat": "magnesium_alloys", "ts": [260, 260], "e": [45, 45], "cte": [26.0, 26.0], "den": [1.77, 1.77], "q": 135, "melt": 630, "creep_A": 5e-4, "n": 4.0},
    "az91d": {"cat": "magnesium_alloys", "ts": [230, 230], "e": [44, 44], "cte": [26.0, 26.0], "den": [1.81, 1.81], "q": 135, "melt": 595, "creep_A": 6e-4, "n": 4.0},

    # HIGH-ENTROPY ALLOYS (HEA)
    "crmnfecioni_cantor": {"cat": "high_entropy_alloys", "ts": [400, 750], "e": [202, 210], "cte": [15.0, 15.0], "den": [7.90, 7.90], "q": 300, "melt": 1400, "creep_A": 3e-5, "n": 4.0},
    "alcocrfeni": {"cat": "high_entropy_alloys", "ts": [800, 1300], "e": [195, 215], "cte": [12.0, 12.0], "den": [6.7, 7.2], "q": 310, "melt": 1300, "creep_A": 2e-5, "n": 4.0},
    "monbtaw": {"cat": "high_entropy_alloys", "ts": [900, 1500], "e": [280, 320], "cte": [6.0, 6.0], "den": [13.8, 13.8], "q": 450, "melt": 2800, "creep_A": 2e-6, "n": 3.0},

    # COMPOSITE & SPECIAL
    "al_sic_mmc": {"cat": "composites", "ts": [300, 500], "e": [85, 110], "cte": [16.0, 18.0], "den": [2.80, 3.10], "q": 180, "melt": 700, "creep_A": 1e-4, "n": 4.0},
    "ods_steel": {"cat": "composites", "ts": [800, 1100], "e": [205, 205], "cte": [10.5, 10.5], "den": [7.8, 7.8], "q": 350, "melt": 1500, "creep_A": 5e-6, "n": 3.5}
}

MATERIAL_COMPOSITION = {
    "iron": {
        "composition": {
            "Fe": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "aluminum": {
        "composition": {
            "Al": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 30,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "copper": {
        "composition": {
            "Cu": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B152"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "nickel": {
        "composition": {
            "Ni": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B162"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "titanium": {
        "composition": {
            "Ti": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B265"
        ],
        "key_failure_modes": [
            "galling",
            "fatigue cracking"
        ]
    },
    "zinc": {
        "composition": {
            "Zn": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.25,
        "standard_specs": [
            "ASTM B69"
        ],
        "key_failure_modes": [
            "creep"
        ]
    },
    "lead": {
        "composition": {
            "Pb": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 5,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B29"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "magnesium": {
        "composition": {
            "Mg": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 45,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B107"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "tungsten": {
        "composition": {
            "W": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 350,
        "fracture_toughness_MPa_m05": 5.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM B760"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "molybdenum": {
        "composition": {
            "Mo": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B387"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "cobalt": {
        "composition": {
            "Co": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "AMS 5796"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "silver": {
        "composition": {
            "Ag": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 25,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.37,
        "standard_specs": [
            "ASTM B413"
        ],
        "key_failure_modes": [
            "tarnishing",
            "wear"
        ]
    },
    "gold": {
        "composition": {
            "Au": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 20,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B562"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "platinum": {
        "composition": {
            "Pt": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 80.0,
        "poisson_ratio": 0.38,
        "standard_specs": [
            "ASTM B561"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "chromium": {
        "composition": {
            "Cr": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.21,
        "standard_specs": [
            "ASTM A481"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "carbon_steel": {
        "composition": {
            "Fe": 99,
            "C": 0.5
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 160,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "corrosion",
            "fatigue cracking"
        ]
    },
    "high_carbon_steel": {
        "composition": {
            "Fe": 98.5,
            "C": 1.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 300,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A686"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "ss304": {
        "composition": {
            "Fe": 70,
            "Cr": 19,
            "Ni": 9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "ss316": {
        "composition": {
            "Fe": 66,
            "Cr": 17,
            "Ni": 12,
            "Mo": 2.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 220,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "ss410": {
        "composition": {
            "Fe": 86,
            "Cr": 12,
            "C": 0.15
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "hydrogen embrittlement"
        ]
    },
    "tool_steel_h13": {
        "composition": {
            "Fe": 90,
            "Cr": 5.0,
            "Mo": 1.5,
            "V": 1.0,
            "C": 0.4
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 600,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A681"
        ],
        "key_failure_modes": [
            "thermal fatigue",
            "brittle fracture"
        ]
    },
    "maraging_steel": {
        "composition": {
            "Fe": 67,
            "Ni": 18,
            "Co": 9,
            "Mo": 5,
            "Ti": 0.6
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "aged",
        "hardness_vickers": 650,
        "fracture_toughness_MPa_m05": 90.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "AMS 6512"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "dual_phase_steel": {
        "composition": {
            "Fe": 97,
            "Mn": 1.5,
            "C": 0.1
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "ferrite-martensite",
        "heat_treatment": "intercritical annealing",
        "hardness_vickers": 280,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A1088"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_2024_t3": {
        "composition": {
            "Al": 93.5,
            "Cu": 4.4,
            "Mg": 1.5,
            "Mn": 0.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T3",
        "hardness_vickers": 120,
        "fracture_toughness_MPa_m05": 35.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4037"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "stress corrosion cracking"
        ]
    },
    "al_6061_t6": {
        "composition": {
            "Al": 97.9,
            "Mg": 1.0,
            "Si": 0.6,
            "Cu": 0.28,
            "Cr": 0.2
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 95,
        "fracture_toughness_MPa_m05": 29.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4027"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_7075_t6": {
        "composition": {
            "Al": 90.0,
            "Zn": 5.6,
            "Mg": 2.5,
            "Cu": 1.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 25.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4045"
        ],
        "key_failure_modes": [
            "stress corrosion cracking",
            "fatigue cracking"
        ]
    },
    "al_5052_h32": {
        "composition": {
            "Al": 97.2,
            "Mg": 2.5,
            "Cr": 0.25
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "H32 strain-hardened",
        "hardness_vickers": 60,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4016"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "cast_al_a380": {
        "composition": {
            "Al": 85.0,
            "Si": 8.5,
            "Cu": 3.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B85"
        ],
        "key_failure_modes": [
            "porosity-induced failure",
            "fatigue cracking"
        ]
    },
    "ti_6al_4v": {
        "composition": {
            "Ti": 90.0,
            "Al": 6.0,
            "V": 4.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 340,
        "fracture_toughness_MPa_m05": 75.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B265",
            "AMS 4911"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "galling"
        ]
    },
    "ti_6al_2sn_4zr_2mo": {
        "composition": {
            "Ti": 86.0,
            "Al": 6.0,
            "Sn": 2.0,
            "Zr": 4.0,
            "Mo": 2.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "duplex annealed",
        "hardness_vickers": 360,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "AMS 4975"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "ti_3al_2_5v": {
        "composition": {
            "Ti": 94.5,
            "Al": 3.0,
            "V": 2.5
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 260,
        "fracture_toughness_MPa_m05": 85.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B338"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "bronze_c932": {
        "composition": {
            "Cu": 83.0,
            "Sn": 7.0,
            "Pb": 7.0,
            "Zn": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "as-cast",
        "heat_treatment": "as-cast",
        "hardness_vickers": 90,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B505"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "brass_c260": {
        "composition": {
            "Cu": 70.0,
            "Zn": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B36"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "brass_c360": {
        "composition": {
            "Cu": 61.5,
            "Zn": 35.5,
            "Pb": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "half-hard",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B16"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "cupronickel_70_30": {
        "composition": {
            "Cu": 70.0,
            "Ni": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 110,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B111"
        ],
        "key_failure_modes": [
            "erosion corrosion"
        ]
    },
    "inconel_625": {
        "composition": {
            "Ni": 61.0,
            "Cr": 21.5,
            "Mo": 9.0,
            "Nb": 3.6,
            "Fe": 4.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 240,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B443",
            "AMS 5599"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "inconel_718": {
        "composition": {
            "Ni": 52.5,
            "Cr": 19.0,
            "Fe": 17.0,
            "Nb": 5.1,
            "Mo": 3.0,
            "Ti": 0.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "precipitation hardened",
        "hardness_vickers": 380,
        "fracture_toughness_MPa_m05": 95.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B637",
            "AMS 5662"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "hastelloy_c276": {
        "composition": {
            "Ni": 57.0,
            "Mo": 16.0,
            "Cr": 15.5,
            "Fe": 5.5,
            "W": 3.8
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "solution annealed",
        "hardness_vickers": 230,
        "fracture_toughness_MPa_m05": 120.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B575"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "monel_400": {
        "composition": {
            "Ni": 63.0,
            "Cu": 31.0,
            "Fe": 2.5,
            "Mn": 2.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 105.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B127"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "az31b_h24": {
        "composition": {
            "Mg": 96.0,
            "Al": 3.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "H24 strain-hardened",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B90"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "az91d": {
        "composition": {
            "Mg": 90.0,
            "Al": 9.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 70,
        "fracture_toughness_MPa_m05": 18.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B94"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "brittle fracture"
        ]
    },
    "crmnfecioni_cantor": {
        "composition": {
            "Cr": 20.0,
            "Mn": 20.0,
            "Fe": 20.0,
            "Co": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "nano-crystalline",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 200.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "alcocrfeni": {
        "composition": {
            "Al": 20.0,
            "Co": 20.0,
            "Cr": 20.0,
            "Fe": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "lamellar",
        "heat_treatment": "annealed",
        "hardness_vickers": 450,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "monbtaw": {
        "composition": {
            "Mo": 25.0,
            "Nb": 25.0,
            "Ta": 25.0,
            "W": 25.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture",
            "oxidation"
        ]
    },
    "al_sic_mmc": {
        "composition": {
            "Al": 80.0,
            "SiC": 20.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "composite",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 180,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM Composite"
        ],
        "key_failure_modes": [
            "particle debonding",
            "fatigue cracking"
        ]
    },
    "ods_steel": {
        "composition": {
            "Fe": 80.0,
            "Cr": 14.0,
            "W": 2.0,
            "Y2O3": 0.3
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    }
}

MATERIAL_COMPOSITION = {
    "iron": {
        "composition": {
            "Fe": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "aluminum": {
        "composition": {
            "Al": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 30,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "copper": {
        "composition": {
            "Cu": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B152"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "nickel": {
        "composition": {
            "Ni": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B162"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "titanium": {
        "composition": {
            "Ti": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B265"
        ],
        "key_failure_modes": [
            "galling",
            "fatigue cracking"
        ]
    },
    "zinc": {
        "composition": {
            "Zn": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.25,
        "standard_specs": [
            "ASTM B69"
        ],
        "key_failure_modes": [
            "creep"
        ]
    },
    "lead": {
        "composition": {
            "Pb": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 5,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B29"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "magnesium": {
        "composition": {
            "Mg": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 45,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B107"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "tungsten": {
        "composition": {
            "W": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 350,
        "fracture_toughness_MPa_m05": 5.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM B760"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "molybdenum": {
        "composition": {
            "Mo": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B387"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "cobalt": {
        "composition": {
            "Co": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "AMS 5796"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "silver": {
        "composition": {
            "Ag": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 25,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.37,
        "standard_specs": [
            "ASTM B413"
        ],
        "key_failure_modes": [
            "tarnishing",
            "wear"
        ]
    },
    "gold": {
        "composition": {
            "Au": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 20,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B562"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "platinum": {
        "composition": {
            "Pt": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 80.0,
        "poisson_ratio": 0.38,
        "standard_specs": [
            "ASTM B561"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "chromium": {
        "composition": {
            "Cr": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.21,
        "standard_specs": [
            "ASTM A481"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "carbon_steel": {
        "composition": {
            "Fe": 99,
            "C": 0.5
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 160,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "corrosion",
            "fatigue cracking"
        ]
    },
    "high_carbon_steel": {
        "composition": {
            "Fe": 98.5,
            "C": 1.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 300,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A686"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "ss304": {
        "composition": {
            "Fe": 70,
            "Cr": 19,
            "Ni": 9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "ss316": {
        "composition": {
            "Fe": 66,
            "Cr": 17,
            "Ni": 12,
            "Mo": 2.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 220,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "ss410": {
        "composition": {
            "Fe": 86,
            "Cr": 12,
            "C": 0.15
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "hydrogen embrittlement"
        ]
    },
    "tool_steel_h13": {
        "composition": {
            "Fe": 90,
            "Cr": 5.0,
            "Mo": 1.5,
            "V": 1.0,
            "C": 0.4
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 600,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A681"
        ],
        "key_failure_modes": [
            "thermal fatigue",
            "brittle fracture"
        ]
    },
    "maraging_steel": {
        "composition": {
            "Fe": 67,
            "Ni": 18,
            "Co": 9,
            "Mo": 5,
            "Ti": 0.6
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "aged",
        "hardness_vickers": 650,
        "fracture_toughness_MPa_m05": 90.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "AMS 6512"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "dual_phase_steel": {
        "composition": {
            "Fe": 97,
            "Mn": 1.5,
            "C": 0.1
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "ferrite-martensite",
        "heat_treatment": "intercritical annealing",
        "hardness_vickers": 280,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A1088"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_2024_t3": {
        "composition": {
            "Al": 93.5,
            "Cu": 4.4,
            "Mg": 1.5,
            "Mn": 0.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T3",
        "hardness_vickers": 120,
        "fracture_toughness_MPa_m05": 35.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4037"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "stress corrosion cracking"
        ]
    },
    "al_6061_t6": {
        "composition": {
            "Al": 97.9,
            "Mg": 1.0,
            "Si": 0.6,
            "Cu": 0.28,
            "Cr": 0.2
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 95,
        "fracture_toughness_MPa_m05": 29.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4027"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_7075_t6": {
        "composition": {
            "Al": 90.0,
            "Zn": 5.6,
            "Mg": 2.5,
            "Cu": 1.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 25.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4045"
        ],
        "key_failure_modes": [
            "stress corrosion cracking",
            "fatigue cracking"
        ]
    },
    "al_5052_h32": {
        "composition": {
            "Al": 97.2,
            "Mg": 2.5,
            "Cr": 0.25
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "H32 strain-hardened",
        "hardness_vickers": 60,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4016"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "cast_al_a380": {
        "composition": {
            "Al": 85.0,
            "Si": 8.5,
            "Cu": 3.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B85"
        ],
        "key_failure_modes": [
            "porosity-induced failure",
            "fatigue cracking"
        ]
    },
    "ti_6al_4v": {
        "composition": {
            "Ti": 90.0,
            "Al": 6.0,
            "V": 4.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 340,
        "fracture_toughness_MPa_m05": 75.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B265",
            "AMS 4911"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "galling"
        ]
    },
    "ti_6al_2sn_4zr_2mo": {
        "composition": {
            "Ti": 86.0,
            "Al": 6.0,
            "Sn": 2.0,
            "Zr": 4.0,
            "Mo": 2.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "duplex annealed",
        "hardness_vickers": 360,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "AMS 4975"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "ti_3al_2_5v": {
        "composition": {
            "Ti": 94.5,
            "Al": 3.0,
            "V": 2.5
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 260,
        "fracture_toughness_MPa_m05": 85.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B338"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "bronze_c932": {
        "composition": {
            "Cu": 83.0,
            "Sn": 7.0,
            "Pb": 7.0,
            "Zn": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "as-cast",
        "heat_treatment": "as-cast",
        "hardness_vickers": 90,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B505"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "brass_c260": {
        "composition": {
            "Cu": 70.0,
            "Zn": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B36"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "brass_c360": {
        "composition": {
            "Cu": 61.5,
            "Zn": 35.5,
            "Pb": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "half-hard",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B16"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "cupronickel_70_30": {
        "composition": {
            "Cu": 70.0,
            "Ni": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 110,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B111"
        ],
        "key_failure_modes": [
            "erosion corrosion"
        ]
    },
    "inconel_625": {
        "composition": {
            "Ni": 61.0,
            "Cr": 21.5,
            "Mo": 9.0,
            "Nb": 3.6,
            "Fe": 4.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 240,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B443",
            "AMS 5599"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "inconel_718": {
        "composition": {
            "Ni": 52.5,
            "Cr": 19.0,
            "Fe": 17.0,
            "Nb": 5.1,
            "Mo": 3.0,
            "Ti": 0.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "precipitation hardened",
        "hardness_vickers": 380,
        "fracture_toughness_MPa_m05": 95.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B637",
            "AMS 5662"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "hastelloy_c276": {
        "composition": {
            "Ni": 57.0,
            "Mo": 16.0,
            "Cr": 15.5,
            "Fe": 5.5,
            "W": 3.8
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "solution annealed",
        "hardness_vickers": 230,
        "fracture_toughness_MPa_m05": 120.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B575"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "monel_400": {
        "composition": {
            "Ni": 63.0,
            "Cu": 31.0,
            "Fe": 2.5,
            "Mn": 2.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 105.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B127"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "az31b_h24": {
        "composition": {
            "Mg": 96.0,
            "Al": 3.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "H24 strain-hardened",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B90"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "az91d": {
        "composition": {
            "Mg": 90.0,
            "Al": 9.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 70,
        "fracture_toughness_MPa_m05": 18.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B94"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "brittle fracture"
        ]
    },
    "crmnfecioni_cantor": {
        "composition": {
            "Cr": 20.0,
            "Mn": 20.0,
            "Fe": 20.0,
            "Co": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "nano-crystalline",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 200.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "alcocrfeni": {
        "composition": {
            "Al": 20.0,
            "Co": 20.0,
            "Cr": 20.0,
            "Fe": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "lamellar",
        "heat_treatment": "annealed",
        "hardness_vickers": 450,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "monbtaw": {
        "composition": {
            "Mo": 25.0,
            "Nb": 25.0,
            "Ta": 25.0,
            "W": 25.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture",
            "oxidation"
        ]
    },
    "al_sic_mmc": {
        "composition": {
            "Al": 80.0,
            "SiC": 20.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "composite",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 180,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM Composite"
        ],
        "key_failure_modes": [
            "particle debonding",
            "fatigue cracking"
        ]
    },
    "ods_steel": {
        "composition": {
            "Fe": 80.0,
            "Cr": 14.0,
            "W": 2.0,
            "Y2O3": 0.3
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    }
}

MATERIAL_COMPOSITION = {
    "iron": {
        "composition": {
            "Fe": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "aluminum": {
        "composition": {
            "Al": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 30,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "copper": {
        "composition": {
            "Cu": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B152"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "nickel": {
        "composition": {
            "Ni": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B162"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "titanium": {
        "composition": {
            "Ti": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B265"
        ],
        "key_failure_modes": [
            "galling",
            "fatigue cracking"
        ]
    },
    "zinc": {
        "composition": {
            "Zn": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.25,
        "standard_specs": [
            "ASTM B69"
        ],
        "key_failure_modes": [
            "creep"
        ]
    },
    "lead": {
        "composition": {
            "Pb": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 5,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B29"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "magnesium": {
        "composition": {
            "Mg": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 45,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B107"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "tungsten": {
        "composition": {
            "W": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 350,
        "fracture_toughness_MPa_m05": 5.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM B760"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "molybdenum": {
        "composition": {
            "Mo": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B387"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "cobalt": {
        "composition": {
            "Co": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "AMS 5796"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "silver": {
        "composition": {
            "Ag": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 25,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.37,
        "standard_specs": [
            "ASTM B413"
        ],
        "key_failure_modes": [
            "tarnishing",
            "wear"
        ]
    },
    "gold": {
        "composition": {
            "Au": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 20,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B562"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "platinum": {
        "composition": {
            "Pt": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 80.0,
        "poisson_ratio": 0.38,
        "standard_specs": [
            "ASTM B561"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "chromium": {
        "composition": {
            "Cr": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.21,
        "standard_specs": [
            "ASTM A481"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "carbon_steel": {
        "composition": {
            "Fe": 99,
            "C": 0.5
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 160,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "corrosion",
            "fatigue cracking"
        ]
    },
    "high_carbon_steel": {
        "composition": {
            "Fe": 98.5,
            "C": 1.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 300,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A686"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "ss304": {
        "composition": {
            "Fe": 70,
            "Cr": 19,
            "Ni": 9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "ss316": {
        "composition": {
            "Fe": 66,
            "Cr": 17,
            "Ni": 12,
            "Mo": 2.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 220,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "ss410": {
        "composition": {
            "Fe": 86,
            "Cr": 12,
            "C": 0.15
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "hydrogen embrittlement"
        ]
    },
    "tool_steel_h13": {
        "composition": {
            "Fe": 90,
            "Cr": 5.0,
            "Mo": 1.5,
            "V": 1.0,
            "C": 0.4
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 600,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A681"
        ],
        "key_failure_modes": [
            "thermal fatigue",
            "brittle fracture"
        ]
    },
    "maraging_steel": {
        "composition": {
            "Fe": 67,
            "Ni": 18,
            "Co": 9,
            "Mo": 5,
            "Ti": 0.6
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "aged",
        "hardness_vickers": 650,
        "fracture_toughness_MPa_m05": 90.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "AMS 6512"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "dual_phase_steel": {
        "composition": {
            "Fe": 97,
            "Mn": 1.5,
            "C": 0.1
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "ferrite-martensite",
        "heat_treatment": "intercritical annealing",
        "hardness_vickers": 280,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A1088"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_2024_t3": {
        "composition": {
            "Al": 93.5,
            "Cu": 4.4,
            "Mg": 1.5,
            "Mn": 0.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T3",
        "hardness_vickers": 120,
        "fracture_toughness_MPa_m05": 35.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4037"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "stress corrosion cracking"
        ]
    },
    "al_6061_t6": {
        "composition": {
            "Al": 97.9,
            "Mg": 1.0,
            "Si": 0.6,
            "Cu": 0.28,
            "Cr": 0.2
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 95,
        "fracture_toughness_MPa_m05": 29.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4027"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_7075_t6": {
        "composition": {
            "Al": 90.0,
            "Zn": 5.6,
            "Mg": 2.5,
            "Cu": 1.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 25.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4045"
        ],
        "key_failure_modes": [
            "stress corrosion cracking",
            "fatigue cracking"
        ]
    },
    "al_5052_h32": {
        "composition": {
            "Al": 97.2,
            "Mg": 2.5,
            "Cr": 0.25
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "H32 strain-hardened",
        "hardness_vickers": 60,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4016"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "cast_al_a380": {
        "composition": {
            "Al": 85.0,
            "Si": 8.5,
            "Cu": 3.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B85"
        ],
        "key_failure_modes": [
            "porosity-induced failure",
            "fatigue cracking"
        ]
    },
    "ti_6al_4v": {
        "composition": {
            "Ti": 90.0,
            "Al": 6.0,
            "V": 4.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 340,
        "fracture_toughness_MPa_m05": 75.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B265",
            "AMS 4911"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "galling"
        ]
    },
    "ti_6al_2sn_4zr_2mo": {
        "composition": {
            "Ti": 86.0,
            "Al": 6.0,
            "Sn": 2.0,
            "Zr": 4.0,
            "Mo": 2.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "duplex annealed",
        "hardness_vickers": 360,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "AMS 4975"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "ti_3al_2_5v": {
        "composition": {
            "Ti": 94.5,
            "Al": 3.0,
            "V": 2.5
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 260,
        "fracture_toughness_MPa_m05": 85.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B338"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "bronze_c932": {
        "composition": {
            "Cu": 83.0,
            "Sn": 7.0,
            "Pb": 7.0,
            "Zn": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "as-cast",
        "heat_treatment": "as-cast",
        "hardness_vickers": 90,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B505"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "brass_c260": {
        "composition": {
            "Cu": 70.0,
            "Zn": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B36"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "brass_c360": {
        "composition": {
            "Cu": 61.5,
            "Zn": 35.5,
            "Pb": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "half-hard",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B16"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "cupronickel_70_30": {
        "composition": {
            "Cu": 70.0,
            "Ni": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 110,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B111"
        ],
        "key_failure_modes": [
            "erosion corrosion"
        ]
    },
    "inconel_625": {
        "composition": {
            "Ni": 61.0,
            "Cr": 21.5,
            "Mo": 9.0,
            "Nb": 3.6,
            "Fe": 4.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 240,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B443",
            "AMS 5599"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "inconel_718": {
        "composition": {
            "Ni": 52.5,
            "Cr": 19.0,
            "Fe": 17.0,
            "Nb": 5.1,
            "Mo": 3.0,
            "Ti": 0.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "precipitation hardened",
        "hardness_vickers": 380,
        "fracture_toughness_MPa_m05": 95.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B637",
            "AMS 5662"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "hastelloy_c276": {
        "composition": {
            "Ni": 57.0,
            "Mo": 16.0,
            "Cr": 15.5,
            "Fe": 5.5,
            "W": 3.8
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "solution annealed",
        "hardness_vickers": 230,
        "fracture_toughness_MPa_m05": 120.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B575"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "monel_400": {
        "composition": {
            "Ni": 63.0,
            "Cu": 31.0,
            "Fe": 2.5,
            "Mn": 2.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 105.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B127"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "az31b_h24": {
        "composition": {
            "Mg": 96.0,
            "Al": 3.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "H24 strain-hardened",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B90"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "az91d": {
        "composition": {
            "Mg": 90.0,
            "Al": 9.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 70,
        "fracture_toughness_MPa_m05": 18.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B94"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "brittle fracture"
        ]
    },
    "crmnfecioni_cantor": {
        "composition": {
            "Cr": 20.0,
            "Mn": 20.0,
            "Fe": 20.0,
            "Co": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "nano-crystalline",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 200.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "alcocrfeni": {
        "composition": {
            "Al": 20.0,
            "Co": 20.0,
            "Cr": 20.0,
            "Fe": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "lamellar",
        "heat_treatment": "annealed",
        "hardness_vickers": 450,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "monbtaw": {
        "composition": {
            "Mo": 25.0,
            "Nb": 25.0,
            "Ta": 25.0,
            "W": 25.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture",
            "oxidation"
        ]
    },
    "al_sic_mmc": {
        "composition": {
            "Al": 80.0,
            "SiC": 20.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "composite",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 180,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM Composite"
        ],
        "key_failure_modes": [
            "particle debonding",
            "fatigue cracking"
        ]
    },
    "ods_steel": {
        "composition": {
            "Fe": 80.0,
            "Cr": 14.0,
            "W": 2.0,
            "Y2O3": 0.3
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    }
}

MATERIAL_COMPOSITION = {
    "iron": {
        "composition": {
            "Fe": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "aluminum": {
        "composition": {
            "Al": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 30,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "copper": {
        "composition": {
            "Cu": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B152"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "nickel": {
        "composition": {
            "Ni": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B162"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "titanium": {
        "composition": {
            "Ti": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B265"
        ],
        "key_failure_modes": [
            "galling",
            "fatigue cracking"
        ]
    },
    "zinc": {
        "composition": {
            "Zn": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.25,
        "standard_specs": [
            "ASTM B69"
        ],
        "key_failure_modes": [
            "creep"
        ]
    },
    "lead": {
        "composition": {
            "Pb": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 5,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B29"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "magnesium": {
        "composition": {
            "Mg": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 45,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B107"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "tungsten": {
        "composition": {
            "W": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 350,
        "fracture_toughness_MPa_m05": 5.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM B760"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "molybdenum": {
        "composition": {
            "Mo": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B387"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "cobalt": {
        "composition": {
            "Co": 100
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "AMS 5796"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "silver": {
        "composition": {
            "Ag": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 25,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.37,
        "standard_specs": [
            "ASTM B413"
        ],
        "key_failure_modes": [
            "tarnishing",
            "wear"
        ]
    },
    "gold": {
        "composition": {
            "Au": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 20,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.44,
        "standard_specs": [
            "ASTM B562"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "platinum": {
        "composition": {
            "Pt": 100
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 40,
        "fracture_toughness_MPa_m05": 80.0,
        "poisson_ratio": 0.38,
        "standard_specs": [
            "ASTM B561"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "chromium": {
        "composition": {
            "Cr": 100
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 10.0,
        "poisson_ratio": 0.21,
        "standard_specs": [
            "ASTM A481"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "carbon_steel": {
        "composition": {
            "Fe": 99,
            "C": 0.5
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 160,
        "fracture_toughness_MPa_m05": 55.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A36"
        ],
        "key_failure_modes": [
            "corrosion",
            "fatigue cracking"
        ]
    },
    "high_carbon_steel": {
        "composition": {
            "Fe": 98.5,
            "C": 1.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 300,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A686"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "ss304": {
        "composition": {
            "Fe": 70,
            "Cr": 19,
            "Ni": 9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 200,
        "fracture_toughness_MPa_m05": 100.0,
        "poisson_ratio": 0.29,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "ss316": {
        "composition": {
            "Fe": 66,
            "Cr": 17,
            "Ni": 12,
            "Mo": 2.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 220,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "ss410": {
        "composition": {
            "Fe": 86,
            "Cr": 12,
            "C": 0.15
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 250,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A240"
        ],
        "key_failure_modes": [
            "hydrogen embrittlement"
        ]
    },
    "tool_steel_h13": {
        "composition": {
            "Fe": 90,
            "Cr": 5.0,
            "Mo": 1.5,
            "V": 1.0,
            "C": 0.4
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "quenched+tempered",
        "hardness_vickers": 600,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.28,
        "standard_specs": [
            "ASTM A681"
        ],
        "key_failure_modes": [
            "thermal fatigue",
            "brittle fracture"
        ]
    },
    "maraging_steel": {
        "composition": {
            "Fe": 67,
            "Ni": 18,
            "Co": 9,
            "Mo": 5,
            "Ti": 0.6
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "aged",
        "hardness_vickers": 650,
        "fracture_toughness_MPa_m05": 90.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "AMS 6512"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "dual_phase_steel": {
        "composition": {
            "Fe": 97,
            "Mn": 1.5,
            "C": 0.1
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "ferrite-martensite",
        "heat_treatment": "intercritical annealing",
        "hardness_vickers": 280,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM A1088"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_2024_t3": {
        "composition": {
            "Al": 93.5,
            "Cu": 4.4,
            "Mg": 1.5,
            "Mn": 0.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T3",
        "hardness_vickers": 120,
        "fracture_toughness_MPa_m05": 35.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4037"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "stress corrosion cracking"
        ]
    },
    "al_6061_t6": {
        "composition": {
            "Al": 97.9,
            "Mg": 1.0,
            "Si": 0.6,
            "Cu": 0.28,
            "Cr": 0.2
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 95,
        "fracture_toughness_MPa_m05": 29.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4027"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "al_7075_t6": {
        "composition": {
            "Al": 90.0,
            "Zn": 5.6,
            "Mg": 2.5,
            "Cu": 1.6
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 25.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4045"
        ],
        "key_failure_modes": [
            "stress corrosion cracking",
            "fatigue cracking"
        ]
    },
    "al_5052_h32": {
        "composition": {
            "Al": 97.2,
            "Mg": 2.5,
            "Cr": 0.25
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "H32 strain-hardened",
        "hardness_vickers": 60,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B209",
            "AMS 4016"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "cast_al_a380": {
        "composition": {
            "Al": 85.0,
            "Si": 8.5,
            "Cu": 3.5
        },
        "crystal_structure": "FCC",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 80,
        "fracture_toughness_MPa_m05": 15.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B85"
        ],
        "key_failure_modes": [
            "porosity-induced failure",
            "fatigue cracking"
        ]
    },
    "ti_6al_4v": {
        "composition": {
            "Ti": 90.0,
            "Al": 6.0,
            "V": 4.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 340,
        "fracture_toughness_MPa_m05": 75.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B265",
            "AMS 4911"
        ],
        "key_failure_modes": [
            "fatigue cracking",
            "galling"
        ]
    },
    "ti_6al_2sn_4zr_2mo": {
        "composition": {
            "Ti": 86.0,
            "Al": 6.0,
            "Sn": 2.0,
            "Zr": 4.0,
            "Mo": 2.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "duplex annealed",
        "hardness_vickers": 360,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "AMS 4975"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    },
    "ti_3al_2_5v": {
        "composition": {
            "Ti": 94.5,
            "Al": 3.0,
            "V": 2.5
        },
        "crystal_structure": "mixed",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 260,
        "fracture_toughness_MPa_m05": 85.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B338"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "bronze_c932": {
        "composition": {
            "Cu": 83.0,
            "Sn": 7.0,
            "Pb": 7.0,
            "Zn": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "as-cast",
        "heat_treatment": "as-cast",
        "hardness_vickers": 90,
        "fracture_toughness_MPa_m05": 45.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B505"
        ],
        "key_failure_modes": [
            "wear"
        ]
    },
    "brass_c260": {
        "composition": {
            "Cu": 70.0,
            "Zn": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 50.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B36"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "brass_c360": {
        "composition": {
            "Cu": 61.5,
            "Zn": 35.5,
            "Pb": 3.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "half-hard",
        "hardness_vickers": 100,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.33,
        "standard_specs": [
            "ASTM B16"
        ],
        "key_failure_modes": [
            "stress corrosion cracking"
        ]
    },
    "cupronickel_70_30": {
        "composition": {
            "Cu": 70.0,
            "Ni": 30.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 110,
        "fracture_toughness_MPa_m05": 70.0,
        "poisson_ratio": 0.34,
        "standard_specs": [
            "ASTM B111"
        ],
        "key_failure_modes": [
            "erosion corrosion"
        ]
    },
    "inconel_625": {
        "composition": {
            "Ni": 61.0,
            "Cr": 21.5,
            "Mo": 9.0,
            "Nb": 3.6,
            "Fe": 4.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 240,
        "fracture_toughness_MPa_m05": 110.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B443",
            "AMS 5599"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "inconel_718": {
        "composition": {
            "Ni": 52.5,
            "Cr": 19.0,
            "Fe": 17.0,
            "Nb": 5.1,
            "Mo": 3.0,
            "Ti": 0.9
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "precipitation hardened",
        "hardness_vickers": 380,
        "fracture_toughness_MPa_m05": 95.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B637",
            "AMS 5662"
        ],
        "key_failure_modes": [
            "creep fatigue"
        ]
    },
    "hastelloy_c276": {
        "composition": {
            "Ni": 57.0,
            "Mo": 16.0,
            "Cr": 15.5,
            "Fe": 5.5,
            "W": 3.8
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "solution annealed",
        "hardness_vickers": 230,
        "fracture_toughness_MPa_m05": 120.0,
        "poisson_ratio": 0.31,
        "standard_specs": [
            "ASTM B575"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "monel_400": {
        "composition": {
            "Ni": 63.0,
            "Cu": 31.0,
            "Fe": 2.5,
            "Mn": 2.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 105.0,
        "poisson_ratio": 0.32,
        "standard_specs": [
            "ASTM B127"
        ],
        "key_failure_modes": [
            "pitting corrosion"
        ]
    },
    "az31b_h24": {
        "composition": {
            "Mg": 96.0,
            "Al": 3.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "equiaxed",
        "heat_treatment": "H24 strain-hardened",
        "hardness_vickers": 75,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B90"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "fatigue cracking"
        ]
    },
    "az91d": {
        "composition": {
            "Mg": 90.0,
            "Al": 9.0,
            "Zn": 1.0
        },
        "crystal_structure": "HCP",
        "grain_structure": "dendritic",
        "heat_treatment": "as-cast",
        "hardness_vickers": 70,
        "fracture_toughness_MPa_m05": 18.0,
        "poisson_ratio": 0.35,
        "standard_specs": [
            "ASTM B94"
        ],
        "key_failure_modes": [
            "galvanic corrosion",
            "brittle fracture"
        ]
    },
    "crmnfecioni_cantor": {
        "composition": {
            "Cr": 20.0,
            "Mn": 20.0,
            "Fe": 20.0,
            "Co": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "FCC",
        "grain_structure": "nano-crystalline",
        "heat_treatment": "annealed",
        "hardness_vickers": 150,
        "fracture_toughness_MPa_m05": 200.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "fatigue cracking"
        ]
    },
    "alcocrfeni": {
        "composition": {
            "Al": 20.0,
            "Co": 20.0,
            "Cr": 20.0,
            "Fe": 20.0,
            "Ni": 20.0
        },
        "crystal_structure": "BCC+FCC",
        "grain_structure": "lamellar",
        "heat_treatment": "annealed",
        "hardness_vickers": 450,
        "fracture_toughness_MPa_m05": 40.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture"
        ]
    },
    "monbtaw": {
        "composition": {
            "Mo": 25.0,
            "Nb": 25.0,
            "Ta": 25.0,
            "W": 25.0
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 30.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "brittle fracture",
            "oxidation"
        ]
    },
    "al_sic_mmc": {
        "composition": {
            "Al": 80.0,
            "SiC": 20.0
        },
        "crystal_structure": "mixed",
        "grain_structure": "composite",
        "heat_treatment": "T6 peak-aged",
        "hardness_vickers": 180,
        "fracture_toughness_MPa_m05": 20.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "ASTM Composite"
        ],
        "key_failure_modes": [
            "particle debonding",
            "fatigue cracking"
        ]
    },
    "ods_steel": {
        "composition": {
            "Fe": 80.0,
            "Cr": 14.0,
            "W": 2.0,
            "Y2O3": 0.3
        },
        "crystal_structure": "BCC",
        "grain_structure": "equiaxed",
        "heat_treatment": "annealed",
        "hardness_vickers": 400,
        "fracture_toughness_MPa_m05": 60.0,
        "poisson_ratio": 0.3,
        "standard_specs": [
            "Research Spec"
        ],
        "key_failure_modes": [
            "creep",
            "fatigue cracking"
        ]
    }
}

