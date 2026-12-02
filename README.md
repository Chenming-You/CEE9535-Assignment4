# Daymet daily mean temperature in Algonquin Park — CEE 9535 Assignment 4

Daily temperature comparison for the maple-leaf phenology project: Daymet V4 R1 (1 km) versus ECCC Algonquin Park East Gate (6080192), 2005–2025 (16 eligible years). Adapted from the [instructor's starter repository](https://github.com/Western-HydroClimEX/cee9535-assignment4-starter) and starter notebook. The original example data, unused example helper and redundant Conda template were removed; this version uses the original API responses and a single pinned pip environment.

## 1. Install the environment (once)

Windows Command Prompt, from the repository root, with Python 3.12 installed:

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

For Linux/macOS, use `python3.12 -m venv .venv`, `source .venv/bin/activate`, then the same pip command. The requirements file is the student's actual Windows Python 3.12.10 pip freeze for the analysis dependencies. Installation requires network access; subsequent analysis does not.

## 2. Run the workflow offline

Windows (same activated CMD):

```bat
run.bat
```

Linux/macOS: `bash run.sh`. The workflow checks original input SHA-256 hashes, units/records, pairing, finite statistics and nonempty outputs. No account, manual edits or downloads are required. Seed: 9535; 2,000 whole-year bootstrap replicates.

## 3. Outputs and elapsed time

- `figures/compare.png` — daily time series and daily scatter with 1:1 line.
- `figures/seasonal_cycle.png` — monthly climatology.
- `results/compare_table.csv` — mean temperatures, bias, 95% interval, correlation, RMSE, May–August means.
- `results/year_completeness.csv`, `results/seasonal_cycle.csv`, `results/retrieval_checks.json` — data quality, seasonal statistics and metadata.
- `data/processed/paired_temperature.csv` and `DATA_CARD_RETRIEVAL.md` — paired data and request provenance (regenerated).

The original Windows run completed in 0.70 s after environment setup; actual runtime varies. Expected results: 16 years, 5,776 pairs, bias +0.309553 °C (95% CI 0.252700–0.370082 °C), r=0.997875, RMSE=0.837926 °C.

## 4. Optional online retrieval (not required for the offline run)

`python src/fetch_data.py` makes the documented requests or skips already logged, checksum-matching responses. To actually request new snapshots, use a separate copy with an empty `data/raw/` directory; never replace the archived responses. Live data may be revised. The original Windows run encountered a certificate-chain error; the successful workaround used the optional `truststore` package to use the OS certificate store, without disabling TLS verification. If required, install it with `python -m pip install truststore`, record its actual version with `python -m pip show truststore`, then run `python src/fetch_data.py --system-trust`. This optional network-only dependency was not recorded in the original analysis freeze and is not needed by reviewers. If validation still fails, check the network or trusted certificates; do not disable TLS verification.

`python src/verify_checksums.py` verifies the archived inputs without network access.

## 5. Licences and citation

Code: MIT (original copyright retained in LICENSE). Data: Daymet V4 R1, DOI [10.3334/ORNLDAAC/2129](https://doi.org/10.3334/ORNLDAAC/2129), NASA open data policy; ECCC, Open Government Licence – Canada. Contains information licensed under the Open Government Licence – Canada. All 25 original responses are redistributed with attribution; no credentials or confidential data are included. See `DATA_CARD.md`, `DATA_CARD_RETRIEVAL.md`, `data/raw/REQUESTS.jsonl` and `CITATION.cff`.
