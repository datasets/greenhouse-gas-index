Long-lived greenhouse gases trapped about twice as much extra heat in 2025 as in 1979, compared with 1750: 3.6 watts for every square metre of the Earth, against 1.8. This dataset gives that warming effect for each gas, every year, with NOAA's Annual Greenhouse Gas Index, which sets 1990 at 1 and stood at 1.56 in 2025.

Updated annually, after NOAA's release (see Upkeep).

## What stands out

- **Carbon dioxide drives the rise.** It accounts for two-thirds of the total today and about four-fifths of the increase since 1990.
- **The CFC ban shows.** The warming effect of CFCs peaked in the late 1990s and has fallen by about 15% since, after the Montreal Protocol phased them out.
- **Their replacements have more than cancelled that out so far.** HFCs were close to zero in 1979 and now warm the planet about as much as HCFCs, the first generation of substitutes, which have started to fall.
- **The equivalent of 544 parts per million.** Counting every long-lived gas as if it were carbon dioxide, the air held 544 ppm in 2025, up from 389 ppm in 1979.

## Data

### data/index.csv

One row per year since 1979.

- `co2`, `ch4`, `n2o`, `cfcs`, `hcfcs`, `hfcs`: the warming effect of carbon dioxide, methane, nitrous oxide, CFCs, HCFCs and HFCs, in watts per square metre, compared with 1750.
- `total`: the sum of all of them.
- `co2_equivalent_ppm`: the carbon dioxide concentration that alone would have the same effect, parts per million.
- `aggi`: the index, total divided by the 1990 total.
- `aggi_change`: change in the total on the year before, as a percentage of the 1990 total.

### data/forcing-by-gas.csv

The same figures with one row per year and gas, and each gas's `share` of the year's total (%).

## Caveats

- **Long-lived gases only.** Ozone, water vapour and the cooling effect of aerosols are not counted, so this is not the total human effect on the climate.
- **Uncertainty.** NOAA puts the uncertainty of the formulas that turn concentrations into warming at about 10%; the concentrations themselves are measured to better than 1% for the main gases.
- **Revised method.** Since 2023 NOAA has used "effective" radiative forcing, which includes fast adjustments of the atmosphere, and recalculated every year. Figures quoted from older releases differ slightly.
- **CFCs and HFCs are groups.** The CFC group includes a few related gases such as carbon tetrachloride and halons (CFCs are 95% of it), and the HFC group includes sulphur hexafluoride. NOAA lists them under its Figure 3.

## Source and licence

Source: NOAA Global Monitoring Laboratory, [Annual Greenhouse Gas Index (AGGI)](https://gml.noaa.gov/aggi/aggi.html), table [AGGI_Table.csv](https://gml.noaa.gov/aggi/AGGI_Table.csv), retrieved 22 December 2026. The file as downloaded is in [`archive/`](https://github.com/datasets/greenhouse-gas-index/tree/main/archive).

Licence: US public domain. NOAA GML says the information on its servers is "in the public domain, unless specifically annotated otherwise, and may be used freely by the public", as long as nobody claims it as their own, implies NOAA's endorsement or passes off changed content as official ([disclaimer](https://gml.noaa.gov/about/disclaimer.html)), and asks to be acknowledged. Reshaped by DataHub, with shares calculated here; NOAA does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/greenhouse-gas-index/blob/main/.github/workflows/update.yml) downloads the table in January, April and each month from October to December, since NOAA updates it once a year (in autumn in 2026). The build stops if the columns change, a year is missing, the gases don't add up to the total or the index doesn't match it. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
