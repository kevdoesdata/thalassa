# Research notes

Paper cards and gauge-comparison notes behind the decisions in
[`poc-plan.md`](poc-plan.md). A card only exists here once its first
2-3 pages have actually been read, per the plan's reading rule.
Anything short of that is marked unverified.

## Paper cards

### Venice/Adriatic slot — HIDRA (read in full)

- **Citation.** Žust, L., Fettich, A., Kristan, M., Ličer, M.
  "HIDRA 1.0: deep-learning-based ensemble sea level forecasting for
  the Northern Adriatic." Preprint, 2020/2021.
- **Institutions.** University of Ljubljana (Faculty of Computer and
  Information Science) and the Slovenian Environment Agency (ARSO).
- **Method.** Ensemble of deep-learning models (CNN + LSTM-style
  branches) taking atmospheric forcing (wind, pressure) and recent
  sea-level observations as input, trained to forecast total sea
  level at Koper, in the Northern Adriatic.
- **Data.** Tide-gauge records at Koper plus ALADIN/SI numerical
  weather prediction fields (wind, pressure) as forcing.
- **Performance.** Benchmarked against the NEMO ocean model used
  operationally by ARSO; HIDRA matches or beats NEMO's skill at
  short lead times, particularly for surge/extreme events, at a
  fraction of NEMO's compute cost.
- **Lead times.** Forecasts out to 72 hours.
- **Limitations.** Single-station model tuned to Koper's specific
  surge dynamics; not demonstrated as transferable to other gauges
  without retraining. Ensemble adds engineering complexity relative
  to a single model.
- **Why it's here instead of the original Venice anchor.** An
  earlier voice session referenced a different six-station,
  120-hour Venice paper (~66% variance explained) that could not be
  re-located through search. HIDRA was substituted as an
  open-access, fully-read, same-region alternative. Flagged here as
  a substitution, not a silent swap.

### Future-tide slot — Le et al. (anchor paper, still pending)

- **Citation.** Le, et al. "Enhancing daily peak water level
  forecasts by combining physics-based estimates with machine
  learning." *Hydrological Sciences Journal*, DOI
  10.1080/02626667.2026.2671902.
- **Region.** Mekong Delta.
- **Status.** **Unverified.** Only the abstract and metadata have
  been read; the full text is paywalled. Per the no-bypass rule,
  Kevin is emailing the author directly for a copy rather than
  routing around the paywall. This is the recipe Thalassa's Step 4
  (known future tide as a model input) is modeled on, so closing
  this out matters before Step 4, not just as a citation nicety.

### Checked and rejected — Cardiff/Yangtze Estuary LightGBM paper

- **Region.** Yangtze Estuary.
- **Method.** LightGBM gradient-boosted model forecasting water
  level from past observations.
- **Why it was read.** Considered as an open-access substitute for
  the Le et al. paper above.
- **Why it was rejected.** Read in full; it only uses past observed
  values as input, not the known future tide. That's a different
  recipe from what Thalassa Step 4 needs, so it doesn't actually
  stand in for the anchor paper despite the surface similarity
  (ML + tide + estuary). Reported here instead of silently swapped
  in, per the reading/honesty rule.

## Gauge comparison (Step 0)

Three NOAA stations compared on record length, gaps, and nearby
weather sensors:

- **Virginia Key, FL (8723214) — chosen.** Instruments on the UM
  Rosenstiel dock since 1994: long, continuous, verified
  water-level record with full weather sensors (wind, air temp,
  water temp, barometric pressure). It's also the exact gauge
  behind the University of Miami's own public daily tide forecast,
  giving Thalassa a ready baseline to score against.
- **Lake Worth Pier — rejected.** Real gap in the record: roughly
  50% complete. The original gauge went historic after 1988; a new
  gauge was added later, breaking record continuity.
- **South Port Everglades — rejected.** Current-gauge record length
  couldn't be pinned down. Older benchmark pages reference different,
  superseded sub-stations, so the modern record's start date is
  unclear.

## Open items

- Le et al. (Mekong) full text — blocked on Kevin's email to the
  author.
- No other anchor papers currently pending read.
