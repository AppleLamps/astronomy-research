#!/usr/bin/env python3
"""Recompute the on-sky residuals of a released Wave 6 orbit."""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from astropy import units as u
from astropy.coordinates import EarthLocation, get_body_barycentric, solar_system_ephemeris
from astropy.time import Time
from astropy.utils import iers

MU = 0.0002959122082855911  # AU^3 / day^2
PLANETS = ('mercury', 'venus', 'earth-moon-barycenter', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune')
GM = MU / np.array([6023600., 408523.71, 328900.56, 3098708., 1047.3486, 3497.898, 22902.98, 19412.24])
LIGHT_DAYS_PER_AU = 0.0057755183
SITE = {'X05': (-70.7494, -30.2446, 2663), 'T09': (-155.4761, 19.8255, 4139)}


def calculate(rows, orbit):
    t = Time([r['utc'].removesuffix('Z') for r in rows], scale='utc')
    t0 = orbit['state_epoch_mjd_tdb']
    dt = t.tdb.mjd - t0
    x = np.array(orbit['state'])
    observer = (get_body_barycentric('earth', t) - get_body_barycentric('sun', t)).xyz.to_value(u.au).T
    for code in {r['observatory_code'] for r in rows}:
        m = np.array([r['observatory_code'] == code for r in rows])
        lon, lat, elevation = SITE[code]
        loc = EarthLocation.from_geodetic(lon*u.deg, lat*u.deg, elevation*u.m)
        observer[m] += loc.get_gcrs_posvel(t[m])[0].xyz.to_value(u.au).T
    tm = Time(np.arange(np.floor(min(t0, t.tdb.mjd.min())) - 4,
                        np.ceil(max(t0, t.tdb.mjd.max())) + 5), format='mjd', scale='tdb')
    sun = get_body_barycentric('sun', tm)
    planet = np.stack([(get_body_barycentric(k, tm)-sun).xyz.to_value(u.au).T
                       for k in PLANETS], axis=1)
    interp = CubicSpline(tm.tdb.mjd-t0, planet, axis=0)

    def dynamics(d, state):
        p = interp(d)
        r = state[:3]
        diff = p-r
        return np.r_[state[3:], -MU*r/np.linalg.norm(r)**3 + np.sum(
            GM[:,None]*(diff/np.linalg.norm(diff, axis=1)[:,None]**3 -
                        p/np.linalg.norm(p, axis=1)[:,None]**3), axis=0)]

    opts = dict(rtol=3e-12, atol=3e-14, max_step=16, dense_output=True, method='DOP853')
    left = solve_ivp(dynamics, (0, min(-2, dt.min()-2)), x, **opts)
    right = solve_ivp(dynamics, (0, max(2, dt.max()+2)), x, **opts)
    assert left.success and right.success

    def position(d):
        m = d < 0
        p = np.empty((len(d), 3))
        p[m] = left.sol(d[m])[:3].T
        p[~m] = right.sol(d[~m])[:3].T
        return p

    p = position(dt)-observer
    for _ in range(3):
        p = position(dt - np.linalg.norm(p, axis=1)*LIGHT_DAYS_PER_AU)-observer
    ra = np.degrees(np.arctan2(p[:,1], p[:,0])) % 360
    dec = np.degrees(np.arctan2(p[:,2], np.linalg.norm(p[:,:2], axis=1)))
    ra_obs = np.array([float(r['ra_deg']) for r in rows])
    dec_obs = np.array([float(r['dec_deg']) for r in rows])
    delta_ra = ((ra-ra_obs+180) % 360-180)*np.cos(np.radians(dec_obs))*3600
    delta_dec = (dec-dec_obs)*3600
    return np.hypot(delta_ra, delta_dec)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--kernel', required=True, type=Path, help='local JPL de440s.bsp file')
    p.add_argument('folders', nargs='*', type=Path)
    a = p.parse_args()
    iers.conf.auto_download = False
    folders = a.folders or sorted(Path(__file__).resolve().parents[1].glob('objects/*'))
    with solar_system_ephemeris.set(str(a.kernel.resolve())):
        for folder in folders:
            if not (folder/'orbit.json').exists():
                continue
            orbit = json.loads((folder/'orbit.json').read_text())
            with (folder/'observations.csv').open(newline='') as f:
                observations = list(csv.DictReader(f))
            residual = calculate(observations, orbit)
            rms = float(np.sqrt(np.mean(residual**2)))
            assert len(observations) == orbit['observations_total'], folder
            assert abs(rms-orbit['rms_sky_arcsec']) < 0.003, (folder, rms)
            print(f'{folder.name}: {len(residual)} observations, sky RMS {rms:.4f} arcsec')


if __name__ == '__main__':
    main()
