Astronomers now find about 3,000 near-Earth asteroids a year, up from a few dozen in 1990, and almost all are smaller than 140 m. Every known near-Earth asteroid, about 43,000, with when it was first seen, its size and whether it is potentially hazardous. From NASA/JPL's Small-Body Database.

Updated weekly from JPL (see Upkeep).

## What stands out

- **First observations rose about 80-fold from 1990 to about 3,000 a year, where they have held since 2020.** 3,151 near-Earth asteroids were first observed in 2025, against 369 in 2000 and 38 in 1990.
- **The big ones are mostly found.** Only 3 asteroids of about 1 km or more have been first observed since 2020, against 49 in 2000 alone. Counted by the year in their designation, usually the year of discovery, it is 21 against 79. Nearly all new finds are smaller than 140 m: 2,862 of the 3,151 in 2025.
- **What is known**: about 43,500 near-Earth asteroids, of which about 875 are 1 km or larger, about 11,800 are 140 m or larger, and about 2,560 are classed as potentially hazardous (big enough and passing close enough to Earth's orbit to watch, not on a collision course).

## Data

### data/neas-found-per-year.csv

One row per year of first observation (1893 to 2026; 2026 is the year so far): the number of near-Earth asteroids first seen that year, split into about 1 km or larger, 140 m to 1 km, smaller than 140 m and unknown size, and how many are potentially hazardous.

### data/near-earth-asteroids.csv

One row per asteroid (about 43,500): designation, full name, date first observed, absolute magnitude (H), measured diameter where known, size band, potentially hazardous flag, and orbit class (Apollo, Amor, Aten or Atira).

Sizes are estimated from brightness, as NASA's Center for Near Earth Object Studies does: H of 17.75 or brighter is about 1 km or larger, up to 22.0 about 140 m or larger. Comets in JPL's near-Earth object group (about 200) are left out. Values come from JPL unchanged; the size bands and yearly counts are our calculation.

## Caveats

- **First observed is not quite discovered.** The year is that of the first observation in JPL's database, which for some asteroids is an archival image found after the discovery, so about 9% appear in an earlier year than the one in their designation. NASA's own discovery counts differ for this reason.
- **Size from brightness is approximate.** An asteroid's true size depends on how reflective it is; H-based bands can be off by a factor of two either way.

## Source and licence

Source: NASA/JPL Solar System Dynamics, Small-Body Database Query API (https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html), near-Earth object group, retrieved 21 December 2026. `archive/sources.json` records the request URL, size and sha256; the 3.4 MB response itself is not stored here.

Licence: public domain. The data come from NASA's Jet Propulsion Laboratory (operated by Caltech for NASA) and are released without restriction as US government data. Please credit: NASA/JPL Solar System Dynamics, data retrieved on 21 December 2026.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) re-fetches the database every Monday and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
