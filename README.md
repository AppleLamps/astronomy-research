# Apple Lamps’ Astronomy Research

An object-by-object archive of this project’s astronomy contributions. Each folder adds observations, an archival linkage, an orbit extension, or an independent test that changes what the evidence supports. A catalog match or repeat recovery alone is not included. Official designations are used when known; provisional research labels are retained for cross-reference.

## Earlier astronomy findings

Browse the [earlier findings index](projects/earlier-findings.md) for DECam, TESS/ZTF, Subaru, Roman, Rubin and Gaia investigations. The index separates previously reported objects with added follow-up, unresolved moving-object candidates, and stellar companion hypotheses. Where verified source files were available, the object folders include the observation or fit records and telescope images.

## Rubin Wave 6

Four 2026 Rubin tracks independently recovered four **already-designated** trans-Neptunian objects. This work linked **24 later Rubin detections** and extended all four orbits. The strongest result links an unassigned **2023 Subaru tracklet** to [2025 NH193](objects/2025-NH193/), extending its observed arc from 21 days to 2.9 years. This archive reports new associations and follow-up, not new-object discovery claims.

| Wave 6 | Official designation | Prior arc | Combined arc | Positions | Sky RMS |
| --- | --- | ---: | ---: | ---: | ---: |
| 001 | [2025 MN398](objects/2025-MN398/) | 18 days | 379.08 days | 16 | 0.122″ |
| 002 | [2025 NL552](objects/2025-NL552/) | 17 days | 372.92 days | 17 | 0.125″ |
| 003 | [2025 NH193](objects/2025-NH193/) | 21 days | 1065.97 days | 18 | 0.087″ |
| 004 | [2025 NX546](objects/2025-NX546/) | 17 days | 377.88 days | 18 | 0.105″ |

The prior arcs describe the published MPC records queried for the analysis. The new fits are independent and have not been submitted to the MPC. See the [public writeup on applelamps.dev](https://applelamps.dev/astronomy#rubin-wave-6).

## How the matches were verified

The original discovery orbits used only 17–21 days of measurements. Projecting those short-arc fits a year forward was not a reliable way to exclude known objects. Instead, we propagated the family of solutions allowed by the 2026 data back to the recorded epochs of cataloged outer-solar-system objects. Matching candidates were then checked against individual MPC observations and tested with held-out data. The fit used topocentric sight lines, light-time corrections, a JPL DE440s planetary ephemeris, and solar and planetary gravity.

Each report separates published observations from the data independently associated here. Sky RMS is the root mean square of the two-dimensional sky-plane residual, with the RA component multiplied by cos(declination). Model values are nominal; precision of printed digits is not a measurement uncertainty.

## Reproduce the residuals

Download [JPL’s DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp), install `requirements.txt` into a Python environment, and run:

```sh
python tools/verify_orbit.py --kernel /path/to/de440s.bsp
```

This propagates the released state vectors and checks the reported residuals against the observation tables. It does not rerun the blind search or refit the orbit. The archive intentionally omits survey data dumps and the outdated preliminary candidate fits.

## Sources

- [Minor Planet Center](https://minorplanetcenter.net/) for designated astrometry and the [Isolated Tracklet File](https://docs.minorplanetcenter.net/mpc-ops-docs/identifications/#the-isolated-tracklet-file-itf).
- [Vera C. Rubin Observatory](https://rubinobservatory.org/) for LSST alert detections, via the [Fink broker](https://fink-portal.org/).
- Subaru archival astrometry as distributed by the MPC; JPL for the DE440s planetary ephemeris.
