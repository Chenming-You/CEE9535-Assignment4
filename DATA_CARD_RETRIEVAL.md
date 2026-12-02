# Retrieval record (generated from actual raw files)

```json
{
  "station_properties": {
    "STN_ID": 42967,
    "STATION_NAME": "ALGONQUIN PARK EAST GATE",
    "PROV_STATE_TERR_CODE": "ON",
    "ENG_PROV_NAME": "ONTARIO",
    "FRE_PROV_NAME": "ONTARIO",
    "COUNTRY": "CAN",
    "LATITUDE": 453200000,
    "LONGITUDE": -781600000,
    "TIMEZONE": "EST",
    "ELEVATION": "397.00",
    "CLIMATE_IDENTIFIER": "6080192",
    "TC_IDENTIFIER": "TNK",
    "WMO_IDENTIFIER": "71581",
    "STATION_TYPE": "Climate-Auto",
    "NORMAL_CODE": null,
    "PUBLICATION_CODE": null,
    "DISPLAY_CODE": null,
    "ENG_STN_OPERATOR_ACRONYM": "MSC",
    "FRE_STN_OPERATOR_ACRONYM": "SMC",
    "ENG_STN_OPERATOR_NAME": "Environment and Climate Change Canada - Meteorological Service of Canada",
    "FRE_STN_OPERATOR_NAME": "Environnement et Changement climatique Canada - Service m\u00e9t\u00e9orologique du Canada",
    "FIRST_DATE": "2004-09-01 14:00:00",
    "LAST_DATE": "2026-11-26 12:30:10",
    "HLY_FIRST_DATE": "2004-09-01 14:00:00",
    "HLY_LAST_DATE": "2026-11-26 12:30:10",
    "DLY_FIRST_DATE": "2004-09-02 00:00:00",
    "DLY_LAST_DATE": "2026-11-26 00:00:00",
    "MLY_FIRST_DATE": "2005-05-01 00:00:00",
    "MLY_LAST_DATE": "2006-12-01 00:00:00",
    "HAS_MONTHLY_SUMMARY": "Y",
    "HAS_NORMALS_DATA": "N",
    "HAS_HOURLY_DATA": "N"
  },
  "station_coordinates": [
    -78.26666666666667,
    45.53333333333333
  ],
  "daymet_metadata": "Latitude: 45.53333333333333  Longitude: -78.26666666666667\nX & Y on Lambert Conformal Conic: 1601487.76 531228.33\nTile: 12111\nElevation: 406 meters\nAll years; all variables; Daymet Software Version 4.0\nHow to cite: Thornton; M.M.; R. Shrestha; Y. Wei; P.E. Thornton; S-C. Kao; and B.E. Wilson. 2022. Daymet: Daily Surface Weather Data on a 1-km Grid for North America; Version 4 R1. ORNL DAAC; Oak Ridge; Tennessee; USA. https://doi.org/10.3334/ORNLDAAC/2129",
  "daymet_header": "year,yday,tmax (deg c),tmin (deg c)",
  "daymet_records": 7665,
  "daymet_expected": 7665,
  "station_records": 7670,
  "station_expected": 7670,
  "station_flag_counts": {
    "": 6998,
    "M": 454,
    "E": 218
  },
  "valid_years": [
    2005,
    2006,
    2007,
    2008,
    2009,
    2015,
    2016,
    2017,
    2018,
    2019,
    2020,
    2021,
    2022,
    2023,
    2024,
    2025
  ],
  "first_paired_date": "2005-01-01",
  "last_paired_date": "2025-12-31",
  "independent_check": {
    "year": 2005,
    "yday": 182,
    "tmax_C": 25.49,
    "tmin_C": 14.34,
    "passed": true
  },
  "station_elevation_m": 397.0,
  "daymet_elevation_m": 406.0,
  "grid_minus_station_elevation_m": 9.0
}
```

## Exact requests and SHA-256

### station.json
- URL: https://api.weather.gc.ca/collections/climate-stations/items?CLIMATE_IDENTIFIER=6080192&f=json&limit=100
- UTC: 2026-11-29T03:53:50.193361+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `6286c0d2d17b95c1601b08d9fbc7ddec669b72ea3b8a1523285340b10c570202`

### daymet.csv
- URL: https://daymet.ornl.gov/single-pixel/api/data?lat=45.53333333333333&lon=-78.26666666666667&vars=tmax,tmin&start=2005-01-01&end=2025-12-31
- UTC: 2026-11-29T04:17:53.930955+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `57784557e56efc5b21d43f49e85419b16af8d1e224f03fbbdd383bdbfc5d3603`

### daymet_check.csv
- URL: https://daymet.ornl.gov/single-pixel/api/data?lat=45.53333333333333&lon=-78.26666666666667&vars=tmax,tmin&start=2005-07-01&end=2005-07-01
- UTC: 2026-11-29T04:17:54.293947+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `940c6a9316efb55f19a0a354dfafd2dad167fc3d285e52236641ae158b389cea`

### eccc_schema.json
- URL: https://api.weather.gc.ca/collections/climate-daily/schema?f=json
- UTC: 2026-11-29T04:17:54.451742+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `77b1472d19dd118776a611a04f22798a86bf80f6453518230c28831fe8b7dc20`

### eccc_2005.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2005-01-01T00:00:00Z/2005-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:54.802473+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `6ea6ae3da3fcaf80977ec72b79f56151961ff91c9a29ebf1ea3cbd3474d2a526`

### eccc_2006.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2006-01-01T00:00:00Z/2006-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:55.111914+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `650d725e476fe7db2e1af6a8eb3d85a4a0cc164374e07ce4e0f2b0a1ac175c66`

### eccc_2007.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2007-01-01T00:00:00Z/2007-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:55.446731+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `c871826a6d67448f852dd94613b829cd9e80358bcaaedc299a081094e3d44dfa`

### eccc_2008.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2008-01-01T00:00:00Z/2008-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:55.892486+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `a161335cce18057d24a48d8677189832dde869dd69653503f2d5632e86fe5e77`

### eccc_2009.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2009-01-01T00:00:00Z/2009-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:56.233315+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `eb8ad56c0d57474db441b2c991dc428a718fa285fa99d9fb65b9a7fbdd1081d4`

### eccc_2010.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2010-01-01T00:00:00Z/2010-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:56.522882+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `20c99825727947127840aa8ebbd0019e165630bb062f34d7e3c5641c4b1b571e`

### eccc_2011.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2011-01-01T00:00:00Z/2011-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:56.876675+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `0245ba6f937b0fed255e60b6e4444c3d0ed75cd025a947c2ae635ccc9c37cdc0`

### eccc_2012.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2012-01-01T00:00:00Z/2012-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:57.205393+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `580f0d119a7713ff52f3d8b9645eff3406dd243d68d74c94cd17a5a0a9dcfd3f`

### eccc_2013.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2013-01-01T00:00:00Z/2013-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:57.557091+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `ca4554b1764466acf5eb12a75f43161b88bd2bc3497f0ade63599bef5fa916b5`

### eccc_2014.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2014-01-01T00:00:00Z/2014-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:57.969195+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `4e10544888585c525cbc38f2af853a98ede74ec507df558d84ad87f735bf2646`

### eccc_2015.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2015-01-01T00:00:00Z/2015-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:58.309039+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `c7c40f7f8940aa5ba1a5ab8ab9db751fc42e9ec92f6344445723365c34171d6a`

### eccc_2016.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2016-01-01T00:00:00Z/2016-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:58.642188+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `61b6fb05710c34edd23ba1b31dffe433540fe593f87a2cee36ea6bca2d2ef963`

### eccc_2017.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2017-01-01T00:00:00Z/2017-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:59.023976+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `cdb7a4cf18b67b3cefc3f7e5c0a87c3b2fd7d8035a302f521de1ebd69b05f5c2`

### eccc_2018.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2018-01-01T00:00:00Z/2018-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:59.538260+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `edfd9324d9e9d2ce4323562247641327a7a69d6185777146c50a5b825ae0f605`

### eccc_2019.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2019-01-01T00:00:00Z/2019-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:17:59.880776+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `19919b3ca439f6d45ad382ddec0748347a7adca11888f06d041d728642617047`

### eccc_2020.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2020-01-01T00:00:00Z/2020-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:00.187248+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `886bd45a45b6900a15d8660763c0c00c433b0f36042463ef5f20a4cbc3effd2a`

### eccc_2021.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2021-01-01T00:00:00Z/2021-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:00.490513+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `d3e070548d684e22c210d704cd4ffaf7a11675ab9d1ea2e567771f980fd0bef0`

### eccc_2022.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2022-01-01T00:00:00Z/2022-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:01.231059+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `2b1b6686144714d8038235361233adb09fa66d703cdebd59a0eed77f9794bda2`

### eccc_2023.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2023-01-01T00:00:00Z/2023-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:02.115150+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `cc88d90ab892ebb911ed21f20e43dbd773da23cb57e89325f5964ab8e1b9d53a`

### eccc_2024.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2024-01-01T00:00:00Z/2024-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:02.518981+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `f4cbaa834f380d0c2e4753cd9176d75d0dceefbdf846128babb17abf266cf8b8`

### eccc_2025.json
- URL: https://api.weather.gc.ca/collections/climate-daily/items?CLIMATE_IDENTIFIER=6080192&datetime=2025-01-01T00:00:00Z/2025-12-31T23:59:59Z&limit=1000&f=json
- UTC: 2026-11-29T04:18:02.861477+00:00
- Client: Python 3.12.10 urllib.request
- SHA-256: `cf5932c2fbcea28929239b5720bcc920de0f57b0c8fa917ead00708f818b3fa2`
