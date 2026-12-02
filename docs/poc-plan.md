# Thalassa V2: Gated POC Plan

*2026-11-30 · Kevin Silva*

A tight, gated plan to prove that a single-station tide forecast can
beat NOAA's plain harmonic prediction, built in public, one small
approved step at a time. Supersedes the plan in *Thalassa: Research
Notes*, which stays untouched as the background library.

## Goal and Ground Rules

**Goal.** Show, in public and in four weeks, whether a simple model
that learns from weather can forecast water level at one NOAA gauge
more accurately than NOAA's plain harmonic tide prediction. Success is
an honest scorecard, not a win. A negative result is publishable.

**Why this matters beyond Florida.** Rising seas and tidal flooding
are a global problem. Venice, coastal China, Portugal, the Mekong Delta
and Gulf Coast researchers are all working on versions of it. Thalassa
borrows from that work and cites it.

**How gates work.**

1. Work happens in small steps, each sized at one to three hours.
2. At the end of every step I stop, report what happened against the
   plan, and wait for Kevin's approval.
3. Any departure from the plan is called out before it happens, and
   logged in the Change Log section with the reason.
4. No step starts until the one before it is approved.

**How research is vetted.** A source counts as read only after its
first two or three pages have been read, not just the title or
abstract. Each paper gets a short card noting its publication year,
number of authors, venue, and any recent activity such as new
versions, citations, or maintained code. A recent, active, multi-author
line of work signals a live problem. An old, abandoned one signals
caution. Anything only seen as a snippet stays labelled unverified.
Full cards and the gauge-comparison writeup live in
[`research-notes.md`](research-notes.md).

**Scope.** One station, one forecast target, one baseline. Computer
vision, citizen photos, groundwater and the portfolio website are
parked — see Parked Ideas.

## Gated Plan

Eight steps over four weeks at about 5 hours a week plus some evening
time. Each step ends at a gate where Kevin approves before the next
begins.

| Step | Week | What happens | Time | Done when (gate) |
|---|---|---|---|---|
| 0 | 0 | Read the two anchor papers in full and write their cards. Compare two or three NOAA gauges on record length, gaps and nearby weather data. | 2–3 h | Station chosen: Virginia Key (8723214), written reason logged. Two paper cards: Venice slot done (HIDRA); future-tide slot pending — anchor paper is paywalled, Kevin is emailing the author for access. |
| 1 | 1 | Create the public repo on Kevin's own GitHub, with README, disclaimer and an empty what-we-got-wrong log. | 1 h | Repo public, README states goal and limits. |
| 2 | 1 | Pull gauge observations and NOAA's harmonic predictions for the station. Plot them. Log gaps and datum issues. | 2–3 h | One raw chart and a data-quality note. |
| 3 | 2 | Compute the baseline: observed minus harmonic prediction, overall error (NOAA's harmonic series has no issuance timestamp, so lead time is undefined here - see Change Log 2026-12-02). No machine learning yet. | 2 h | First baseline chart published to the repo. |
| 4 | 2 | Add wind and pressure data. Build the feature table, including the known future tide. | 2–3 h | Feature table with documented sources and gaps. |
| 5 | 3 | Train the simplest residual model, linear then gradient boosting. Score on a held-out period. | 3 h | Model versus baseline numbers, win or lose, recorded. |
| 6 | 3 | Break error out by lead time (Thalassa's own model has a real issuance time) and event severity. List the five worst misses. | 2 h | Scorecard table and worst-miss list. |
| 7 | 4 | Schedule a daily job that refreshes data and re-scores. Publish one page and one write-up. | 3–4 h | Page live, job running, write-up published. |

### Cut order if time runs short

1. Drop the daily automation polish in step 7. Keep the manual
   scorecard.
2. Drop gradient boosting in step 5. Keep linear.
3. Never cut step 6. Honest scoring is the point.

### Not in this plan

Deep learning, groundwater, rainfall beyond basic weather inputs, photo
submissions, computer vision, a custom domain and a designed front end.

## Station Decision

Virginia Key (NOAA 8723214) chosen. Instruments installed on the UM
Rosenstiel dock in 1994, giving a long continuous verified water-level
record with full weather sensors (wind, air temp, water temp,
barometric pressure). It's also the exact gauge the University of
Miami's own daily tide-forecast work already uses, giving Thalassa a
ready public baseline to score against. Lake Worth Pier has a real gap
(roughly 50% complete; old gauge went historic after 1988, a new gauge
was added later). South Port Everglades' current-gauge record length
couldn't be pinned down; older bench-mark pages reference different,
superseded sub-stations.

## Parked Ideas

Kept out of the POC on purpose. Details live in *Thalassa: Research
Notes*.

- **Projects Two and Three.** Canopy Eyes (computer vision on satellite
  imagery) and Field Agent (an evaluated environmental agent). Revisit
  after the POC ships.
- **Citizen flood photos.** Strong idea, tied to FIU's Catch the Tide.
  Needs the forecast backbone first.
- **Groundwater, rain and the karst angle.** The possible original
  contribution. Version two, after the baseline works.
- **Deep learning and foundation models.** Only after the simple model
  is scored.
- **Public tool features.** Forecast page, uncertainty display,
  submissions. After the scorecard.
- **Portfolio website.** kodasilva.com stays as is. Rebuild on a new
  repo after the POC, using real results as material.

## Change Log

Every deviation from the plan and every approval goes here, newest
first.

| Date | Change or approval | Reason | Approved by |
|---|---|---|---|
| 2026-12-02 | Step 3: NOAA's harmonic series has no forecast-issuance timestamp, so lead-time error is undefined for it. Baseline now reports overall error (optionally by severity); lead-time breakdown moves to Step 5+, where Thalassa's own model has a real issuance time. | Caught during Step 3 scoring; avoids inventing lead hours that don't exist for a standing harmonic table. | Kevin |
| 2026-12-02 | Added `docs/research-notes.md`: full HIDRA/Le et al./Cardiff-Yangtze paper cards and gauge-comparison writeup, previously only in chat. | Kept research durable and linked, not scattered in chat history. | Kevin |
| 2026-12-01 | Repo scaffolding built (PEP 8/517 layout, ruff/black/mypy/pytest, CI, Colab/Kaggle notebook). | Step 1 of the gated plan. | Kevin |
| 2026-11-30 | Gate 0 gauge comparison done. Virginia Key (8723214) chosen. Venice paper card done (open-access substitute, HIDRA). Future-tide paper card pending — anchor paper paywalled, Kevin emailing the author. | Reading rule requires full first pages, not snippets. | Kevin |
| 2026-11-30 | V2 plan created. Eight gated steps replace the four-week table in the research notes. | Tighter scope, small steps, human approval at each gate. | Kevin |
