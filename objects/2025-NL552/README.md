# 2025 NL552

**W6_RUBIN_002 · Independent recovery of a known trans-Neptunian object**

The combined orbit uses **17 positions spanning 372.92 days** (10 published 2025 Rubin positions + 7 recovered 2026 Rubin positions), with **0.125″** sky-plane RMS. The [Minor Planet Center record](https://minorplanetcenter.net/db_search/show_object?object_id=2025%20NL552) had a 17 days arc when checked for this analysis. Fitting without the first and last dates still predicts the withheld positions within 0.129″.

Seven detections over four UTC dates support a nearly circular orbit. Pixel checks of public Fink difference and template stamps support the mover; a nearby Pan-STARRS isolated tracklet had incompatible motion.

| Heliocentric element | Nominal value |
| --- | ---: |
| Semimajor axis | 44.074 AU |
| Eccentricity | 0.01310 |
| Inclination | 4.254° |
| Perihelion distance | 43.497 AU |
| Aphelion distance | 44.652 AU |

Epoch: **2026-07-06 04:13:15.686 TDB**, ecliptic J2000. These are independent osculating elements, not an MPC update or long-term dynamical classification.

- [Observation table](observations.csv): UTC, equatorial positions, provenance, observation IDs and fitted sky-plane residuals. Rubin alert times were converted from TAI to UTC; its alert ID column uses individual measurement IDs.
- [Orbit and reference state](orbit.json): machine-readable fit with units, frame and epochs.
- [Replay the fit residuals](../../README.md#files-and-verification) with JPL DE440s.
- [Rubin images](rubin-cutouts.webp): science, static template, and difference stamps for selected 2026 alerts. Image time labels are original Rubin MJD (TAI); the observation table uses UTC.

![Rubin science, template and difference cutouts centered on 2025 NL552 on selected dates](rubin-cutouts.webp)

Credit: Vera C. Rubin Observatory / LSST alert images and astrometry, distributed by [Fink](https://fink-portal.org/); published astrometry from the MPC. Apple Lamps linked the archival observations and fit the extended orbit. No submission has been made to the MPC from this work.
