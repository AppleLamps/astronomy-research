# 2025 NX546

**W6_RUBIN_004 · Independent recovery of a known trans-Neptunian object**

The combined orbit uses **18 positions spanning 377.88 days** (12 published 2025 Rubin positions + 6 recovered 2026 Rubin positions), with **0.105″** sky-plane RMS. The [Minor Planet Center record](https://minorplanetcenter.net/db_search/show_object?object_id=2025%20NX546) had a 17 days arc when checked for this analysis. Fitting without the first and last dates still predicts the withheld positions within 0.107″.

The later detections constrain a high-inclination, eccentric orbit. Its semimajor axis alone does not establish a Neptune resonance. Checks of earlier DECam images did not yield a confirmed precovery.

| Heliocentric element | Nominal value |
| --- | ---: |
| Semimajor axis | 39.279 AU |
| Eccentricity | 0.26211 |
| Inclination | 14.685° |
| Perihelion distance | 28.984 AU |
| Aphelion distance | 49.574 AU |

Epoch: **2026-07-05 14:40:42.878 TDB**, ecliptic J2000. These are independent osculating elements, not an MPC update or long-term dynamical classification.

- [Observation table](observations.csv): UTC, equatorial positions, provenance, observation IDs and fitted sky-plane residuals. Rubin alert times were converted from TAI to UTC; its alert ID column uses individual measurement IDs.
- [Orbit and reference state](orbit.json): machine-readable fit with units, frame and epochs.
- [Replay the fit residuals](../../README.md#files-and-verification) with JPL DE440s.
- [Rubin images](rubin-cutouts.webp): science, static template, and difference stamps for selected 2026 alerts. Image time labels are original Rubin MJD (TAI); the observation table uses UTC.

![Rubin science, template and difference cutouts centered on 2025 NX546 on selected dates](rubin-cutouts.webp)

Credit: Vera C. Rubin Observatory / LSST alert images and astrometry, distributed by [Fink](https://fink-portal.org/); published astrometry from the MPC. Apple Lamps linked the archival observations and fit the extended orbit. No submission has been made to the MPC from this work.
