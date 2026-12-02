from pathlib import Path
import hashlib, io, json, re
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw'
SITE = 'Algonquin Park East Gate'
CLIMATE_ID = '6080192'
START, END = 2005, 2025
SEED = 9535

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def daymet(path):
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    k = next(i for i, line in enumerate(lines) if line.strip().startswith('year,'))
    df = pd.read_csv(io.StringIO('\n'.join(lines[k:])), skipinitialspace=True)
    df.columns = df.columns.str.strip()
    for v in ('tmax', 'tmin'):
        name = next(c for c in df if c.split(' ')[0] == v)
        if not re.search(r'\((?:deg\s*c|degrees?\s*c|°c|c)\)', name, re.I):
            raise ValueError(f'Unexpected Daymet units: {name}')
        df[v] = pd.to_numeric(df[name], errors='coerce').replace(-9999, float('nan'))
    return df, '\n'.join(lines[:k]), lines[k]

def verify():
    log = RAW/'REQUESTS.jsonl'
    records = [json.loads(l) for l in log.read_text().splitlines() if l.strip()]
    names = {r['file'] for r in records}
    required = {'station.json','daymet.csv','daymet_check.csv','eccc_schema.json'} | {f'eccc_{y}.json' for y in range(START, END+1)}
    if not required <= names: raise ValueError(f'Missing request records: {required-names}')
    for r in records:
        if sha(RAW/r['file']) != r['sha256']: raise ValueError(f"Checksum mismatch: {r['file']}")
    print(f'Verified {len(records)} raw response checksums')
    return records
