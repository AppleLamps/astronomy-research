# 2025 NH193

**W6_RUBIN_003 · Independent recovery of a known trans-Neptunian object**

The combined orbit uses **18 positions spanning 1065.97 days** (10 published 2025 Rubin positions + 6 recovered 2026 Rubin positions + 2 earlier Subaru positions), with **0.087″** sky-plane RMS. The [Minor Planet Center record](https://minorplanetcenter.net/db_search/show_object?object_id=2025%20NH193) had a 21 days arc when checked for this analysis.

The 2026 Rubin recoveries link two previously unassigned Subaru measurements from August 13, 2023 (MPC ITF tracklet `t755411`, T09) to the designated object. A fit using only the 2025 and 2026 Rubin positions predicts both Subaru measurements within 0.92″. The 2023 and 2026 data also predict the withheld 2025 Rubin positions within 0.19″. The fit places perihelion inside Neptune’s orbital distance, but does not by itself establish a future close encounter, a resonance, or a long-term dynamical class.

| Heliocentric element | Nominal value |
| --- | ---: |
| Semimajor axis | 119.062 AU |
| Eccentricity | 0.77204 |
| Inclination | 10.242° |
| Perihelion distance | 27.141 AU |
| Aphelion distance | 210.982 AU |

Epoch: **2025-07-18 00:00:00.000 TDB**, ecliptic J2000. These are independent osculating elements, not an MPC update or long-term dynamical classification.

- [Observation table](observations.csv): UTC, equatorial positions, provenance, observation IDs and fitted sky-plane residuals. Rubin alert times were converted from TAI to UTC; its alert ID column uses individual measurement IDs. Subaru rows retain the original tracklet ID and are not duplicate submissions.
- [Orbit and reference state](orbit.json): machine-readable fit with units, frame and epochs.
- [Replay the fit residuals](../../README.md#files-and-verification) with JPL DE440s.
- [Rubin images](rubin-cutouts.webp): science, static template, and difference stamps for selected 2026 alerts. Image time labels are original Rubin MJD (TAI); the observation table uses UTC.

![Rubin science, template and difference cutouts centered on 2025 NH193 on selected dates](rubin-cutouts.webp)

Credit: Vera C. Rubin Observatory / LSST alert images and astrometry, distributed by [Fink](https://fink-portal.org/); published astrometry from the MPC. Apple Lamps linked the archival observations and fit the extended orbit. No submission has been made to the MPC from this work.
