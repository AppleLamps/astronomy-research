# 2025 MN398

**W6_RUBIN_001 · Independent recovery of a known trans-Neptunian object**

The combined orbit uses **16 positions spanning 379.08 days** (11 published 2025 Rubin positions + 5 recovered 2026 Rubin positions), with **0.122″** sky-plane RMS. The [Minor Planet Center record](https://minorplanetcenter.net/db_search/show_object?object_id=2025%20MN398) had a 18 days arc when checked for this analysis. Fitting without the first and last dates still predicts the withheld positions within 0.098″.

The additional positions replace a poorly constrained discovery orbit with a low-eccentricity orbit near 44 AU. This result does not rely on the separate July 1, 2025 image lead.

| Heliocentric element | Nominal value |
| --- | ---: |
| Semimajor axis | 44.156 AU |
| Eccentricity | 0.05535 |
| Inclination | 1.090° |
| Perihelion distance | 41.712 AU |
| Aphelion distance | 46.600 AU |

Epoch: **2026-07-07 06:27:32.244 TDB**, ecliptic J2000. These are independent osculating elements, not an MPC update or long-term dynamical classification.

- [Observation table](observations.csv): UTC, equatorial positions, provenance, observation IDs and fitted sky-plane residuals. Rubin alert times were converted from TAI to UTC; its alert ID column uses individual measurement IDs.
- [Orbit and reference state](orbit.json): machine-readable fit with units, frame and epochs.
- [Replay the fit residuals](../../README.md#files-and-verification) with JPL DE440s.
- [Rubin images](rubin-cutouts.webp): science, static template, and difference stamps for selected 2026 alerts. Image time labels are original Rubin MJD (TAI); the observation table uses UTC.

![Rubin science, template and difference cutouts centered on 2025 MN398 on selected dates](rubin-cutouts.webp)

Credit: Vera C. Rubin Observatory / LSST alert images and astrometry, distributed by [Fink](https://fink-portal.org/); published astrometry from the MPC. Apple Lamps linked the archival observations and fit the extended orbit. No submission has been made to the MPC from this work.
