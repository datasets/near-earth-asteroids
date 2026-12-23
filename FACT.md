# Fact sheet (for the fact check; excluded from DataHub sync)

This check was made on 19 December 2026 data. README.md has since been updated to newer data; see its text for the current release.

```sh
python3 - <<'PY'
import csv
t={int(r['year']):r for r in csv.DictReader(open('data/neas-found-per-year.csv'))}
print({y:(t[y]['total'], t[y]['size_1km_plus'], t[y]['size_140m_to_1km'], t[y]['size_under_140m']) for y in (1990,2000,2025)})
print('1 km+ since 2020', sum(int(t[y]['size_1km_plus']) for y in range(2020, 2027)))
a=list(csv.DictReader(open('data/near-earth-asteroids.csv')))
print(len(a), sum(r['size_band']=='1 km and larger' for r in a), sum(r['size_band'] in ('1 km and larger','140 m to 1 km') for r in a), sum(r['potentially_hazardous']=='true' for r in a))
PY
```

Expected: 1990 38 found (20 of 1 km+); 2000 369 (49 of 1 km+); 2025 3,152 (2 of 1 km+, 288 of 140 m-1 km, 2,862 under 140 m). 1 km+ first observed 2020-2026: 3. Totals: 43,454 asteroids, 875 of 1 km+, 11,815 of 140 m+ ("11,800"), 2,557 potentially hazardous. Comets left out: 209 ("about 200").
