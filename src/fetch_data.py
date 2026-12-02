"""Separate, online retrieval; original response bytes are never overwritten.
Adapted from retrieval patterns in the CEE 9535 starter notebook (2026).
"""
import json, sys, urllib.parse, urllib.request, time
from datetime import datetime, timezone
from common import RAW, CLIMATE_ID, START, END, sha, daymet, verify
BASE='https://api.weather.gc.ca/collections/'
DM='https://daymet.ornl.gov/single-pixel/api/data'

def fetch(name, base, params):
    RAW.mkdir(parents=True, exist_ok=True)
    path=RAW/name; log=RAW/'REQUESTS.jsonl'
    url=base+'?'+urllib.parse.urlencode(params, safe=':,/')
    previous=[json.loads(s) for s in log.read_text().splitlines()] if log.exists() else []
    if path.exists():
        if not any(r['file']==name and r['sha256']==sha(path) and r['url']==url for r in previous):
            raise RuntimeError(f'{name} exists without matching provenance; do not overwrite it. Investigate first.')
        print('Already retrieved:', name); return path
    if any(r['file']==name for r in previous): raise RuntimeError(f'Missing logged raw file: {name}')
    for attempt in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'CEE9535 reproducibility coursework/1.0'})
            with urllib.request.urlopen(req,timeout=120) as response:
                data=response.read(); actual=response.geturl(); content=response.headers.get('Content-Type','')
            if name.endswith('.json'): json.loads(data)
            if name.endswith('.csv') and b'year,' not in data: raise ValueError('Daymet did not return the expected CSV')
            break
        except Exception:
            if attempt==2: raise
            time.sleep(2**attempt)
    path.write_bytes(data)
    record=dict(file=name,url=url,resolved_url=actual,params=params,access_utc=datetime.now(timezone.utc).isoformat(),sha256=sha(path),bytes=len(data),content_type=content,client=f'Python {sys.version.split()[0]} urllib.request')
    with log.open('a',encoding='utf-8') as f: f.write(json.dumps(record)+'\n')
    print('Retrieved:',name); return path

def main():
    st=fetch('station.json',BASE+'climate-stations/items',dict(CLIMATE_IDENTIFIER=CLIMATE_ID,f='json',limit=100))
    fs=json.loads(st.read_text())['features']
    if len(fs)!=1: raise ValueError(f'Expected one station; got {len(fs)}. Inspect station.json.')
    lon,lat=fs[0]['geometry']['coordinates'][:2]
    print('Station metadata:',fs[0]['properties'],lat,lon)
    args=dict(lat=lat,lon=lon,vars='tmax,tmin')
    dm=fetch('daymet.csv',DM,dict(args,start=f'{START}-01-01',end=f'{END}-12-31'))
    daymet(dm)
    fetch('daymet_check.csv',DM,dict(args,start=f'{START}-07-01',end=f'{START}-07-01'))
    fetch('eccc_schema.json',BASE+'climate-daily/schema',dict(f='json'))
    for y in range(START,END+1):
        p=fetch(f'eccc_{y}.json',BASE+'climate-daily/items',dict(CLIMATE_IDENTIFIER=CLIMATE_ID,datetime=f'{y}-01-01T00:00:00Z/{y}-12-31T23:59:59Z',limit=1000,f='json'))
        obj=json.loads(p.read_text())
        if any(link.get('rel')=='next' for link in obj.get('links',[])) or obj.get('numberMatched',0)>len(obj['features']):
            raise ValueError(f'Unexpected pagination for {y}; inspect response before analysis.')
    verify()
    print('Retrieval complete. Run the offline analysis next.')
if __name__=='__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--system-trust', action='store_true', help='Use operating-system TLS trust via optional truststore; never disable verification.')
    args = parser.parse_args()
    if args.system_trust:
        import truststore
        truststore.inject_into_ssl()
    main()
