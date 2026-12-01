/* MHPSS Nepal -- staff deployed, by district and palika. Built by
   tools/workforce-build.py from the de-identified workforce roster; counts only,
   no person, no place of work, nothing below a palika. A number of one or two
   is "lt3"; a number hidden so that a neighbour cannot be worked out is "ge3".
   Do not edit by hand: rebuild, then run tools/workforce-build.py check. */
window.WORKFORCE = {
 "schema": 1,
 "exported": "2026-09-14",
 "exported_cmc": "2026-11-19",
 "built": "2026-12-01",
 "floor": 3,
 "people": 278,
 "cadre_order": [
  "PSYT",
  "CPSY",
  "PSY",
  "PNUR",
  "PSC",
  "CPSW",
  "VOL",
  "OTH",
  "NS"
 ],
 "cadres": {
  "PSYT": 12,
  "CPSY": 10,
  "PSY": 24,
  "PNUR": "lt3",
  "PSC": 134,
  "CPSW": 37,
  "VOL": 39,
  "OTH": 16,
  "NS": 4
 },
 "districts": [
  {
   "d": "NP0328",
   "n": 94,
   "c": {
    "PSYT": 6,
    "CPSY": "ge3",
    "PSY": 10,
    "PNUR": "lt3",
    "PSC": 41,
    "CPSW": 12,
    "VOL": 15,
    "OTH": 3,
    "NS": "lt3"
   }
  },
  {
   "d": "NP0329",
   "n": 63,
   "c": {
    "PSYT": 0,
    "CPSY": "lt3",
    "PSY": "ge3",
    "PNUR": 0,
    "PSC": 25,
    "CPSW": 18,
    "VOL": 9,
    "OTH": "lt3",
    "NS": 0
   }
  },
  {
   "d": "NP0330",
   "n": 29,
   "c": {
    "PSYT": 0,
    "CPSY": "lt3",
    "PSY": 0,
    "PNUR": 0,
    "PSC": 23,
    "CPSW": "ge3",
    "VOL": 0,
    "OTH": 0,
    "NS": 0
   }
  },
  {
   "d": "NP0327",
   "n": 45,
   "c": {
    "PSYT": 3,
    "CPSY": "ge3",
    "PSY": 6,
    "PNUR": 0,
    "PSC": "ge3",
    "CPSW": 0,
    "VOL": "ge3",
    "OTH": 5,
    "NS": "lt3"
   }
  },
  {
   "d": "NP0447",
   "n": "lt3"
  },
  {
   "d": "outside",
   "n": 4,
   "c": {
    "PSYT": "lt3",
    "CPSY": 0,
    "PSY": 0,
    "PNUR": "lt3",
    "PSC": 0,
    "CPSW": 0,
    "VOL": 0,
    "OTH": "lt3",
    "NS": 0
   }
  },
  {
   "d": "none",
   "n": 47,
   "c": {
    "PSYT": 3,
    "CPSY": "lt3",
    "PSY": "lt3",
    "PNUR": 0,
    "PSC": 27,
    "CPSW": 0,
    "VOL": 9,
    "OTH": 4,
    "NS": "lt3"
   }
  }
 ],
 "palikas": {
  "NP0328": [
   {
    "p": "NP0328301",
    "n": 42,
    "c": {
     "PSYT": "ge3",
     "CPSY": 3,
     "PSY": 6,
     "PNUR": 0,
     "PSC": 19,
     "CPSW": 8,
     "VOL": 0,
     "OTH": "lt3",
     "NS": 0
    }
   },
   {
    "p": "NP0328302",
    "n": 16,
    "c": {
     "PSYT": "lt3",
     "CPSY": 0,
     "PSY": "lt3",
     "PNUR": "lt3",
     "PSC": "ge3",
     "CPSW": 0,
     "VOL": 0,
     "OTH": 0,
     "NS": "lt3"
    }
   },
   {
    "p": "NP0328402",
    "n": 5,
    "c": {
     "PSYT": 0,
     "CPSY": 0,
     "PSY": "lt3",
     "PNUR": 0,
     "PSC": "lt3",
     "CPSW": "lt3",
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "unnamed",
    "n": 33,
    "c": {
     "PSYT": "lt3",
     "CPSY": "lt3",
     "PSY": "lt3",
     "PNUR": 0,
     "PSC": 11,
     "CPSW": "lt3",
     "VOL": 15,
     "OTH": "lt3",
     "NS": 0
    }
   }
  ],
  "NP0329": [
   {
    "p": "NP0329402",
    "n": 14,
    "c": {
     "PSYT": 0,
     "CPSY": 0,
     "PSY": "lt3",
     "PNUR": 0,
     "PSC": "ge3",
     "CPSW": "ge3",
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "NP0329403",
    "n": 13,
    "c": {
     "PSYT": 0,
     "CPSY": "lt3",
     "PSY": 0,
     "PNUR": 0,
     "PSC": "ge3",
     "CPSW": 7,
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "NP0329404",
    "n": 7,
    "c": {
     "PSYT": 0,
     "CPSY": 0,
     "PSY": 0,
     "PNUR": 0,
     "PSC": 3,
     "CPSW": 4,
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "unnamed",
    "n": 29,
    "c": {
     "PSYT": 0,
     "CPSY": "lt3",
     "PSY": 6,
     "PNUR": 0,
     "PSC": 9,
     "CPSW": "lt3",
     "VOL": 9,
     "OTH": "lt3",
     "NS": 0
    }
   }
  ],
  "NP0330": [
   {
    "p": "NP0330301",
    "n": "lt3"
   },
   {
    "p": "NP0330302",
    "n": "lt3"
   },
   {
    "p": "NP0330408",
    "n": "lt3"
   },
   {
    "p": "NP0330409",
    "n": 5,
    "c": {
     "PSYT": 0,
     "CPSY": 0,
     "PSY": 0,
     "PNUR": 0,
     "PSC": "ge3",
     "CPSW": "lt3",
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "NP0330410",
    "n": 6,
    "c": {
     "PSYT": 0,
     "CPSY": 0,
     "PSY": 0,
     "PNUR": 0,
     "PSC": "ge3",
     "CPSW": "lt3",
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   },
   {
    "p": "unnamed",
    "n": 14,
    "c": {
     "PSYT": 0,
     "CPSY": "lt3",
     "PSY": 0,
     "PNUR": 0,
     "PSC": "ge3",
     "CPSW": 0,
     "VOL": 0,
     "OTH": 0,
     "NS": 0
    }
   }
  ],
  "NP0327": [
   {
    "p": "NP0327101",
    "n": "lt3"
   },
   {
    "p": "NP0327305",
    "n": "lt3"
   },
   {
    "p": "unnamed",
    "n": 43,
    "c": {
     "PSYT": 3,
     "CPSY": "ge3",
     "PSY": 5,
     "PNUR": 0,
     "PSC": 19,
     "CPSW": 0,
     "VOL": 6,
     "OTH": 5,
     "NS": "lt3"
    }
   }
  ]
 },
 "organisations": {
  "NP0328": [
   [
    "CMC-Nepal",
    30,
    false
   ],
   [
    "TPO Nepal",
    18,
    false
   ],
   [
    "NRCS",
    17,
    false
   ],
   [
    "CWIN Nepal",
    15,
    false
   ],
   [
    "KOSHISH",
    3,
    false
   ],
   [
    "Kathmandu Medical College",
    "lt3",
    false
   ],
   [
    "KCH",
    "lt3",
    true
   ],
   [
    "Vidushi Psychological Support Center / Antardhoni Nepal",
    "lt3",
    false
   ],
   [
    "",
    9,
    false
   ]
  ],
  "NP0329": [
   [
    "CMC-Nepal",
    33,
    false
   ],
   [
    "CWIN Nepal",
    9,
    false
   ],
   [
    "NRCS",
    9,
    false
   ],
   [
    "TPO Nepal",
    3,
    false
   ],
   [
    "Happy Club / Manobislesan Kendra",
    "lt3",
    true
   ],
   [
    "SOMHPIN",
    "lt3",
    true
   ],
   [
    "",
    7,
    false
   ]
  ],
  "NP0330": [
   [
    "CWIN Nepal",
    12,
    false
   ],
   [
    "CMC-Nepal",
    8,
    false
   ],
   [
    "TPO Nepal",
    3,
    false
   ],
   [
    "",
    6,
    false
   ]
  ],
  "NP0327": [
   [
    "CMC-Nepal",
    12,
    false
   ],
   [
    "CWIN Nepal",
    10,
    false
   ],
   [
    "Vidushi Psychological Support Center / Antardhoni Nepal",
    7,
    false
   ],
   [
    "KMC",
    6,
    true
   ],
   [
    "NRCS",
    3,
    false
   ],
   [
    "Kathmandu Medical College",
    "lt3",
    false
   ],
   [
    "Kanti",
    "lt3",
    true
   ],
   [
    "Kanti Children's Hospital",
    "lt3",
    false
   ],
   [
    "TPO Nepal",
    "lt3",
    false
   ],
   [
    "",
    7,
    false
   ]
  ]
 },
 "placed": {
  "palika": 112,
  "district_only": 115,
  "none": 47
 }
};
