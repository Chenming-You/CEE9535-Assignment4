"""Offline daily comparison. Adapted from assignment starter notebook methods."""
import calendar, json, math, re, time
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from common import ROOT, RAW, START, END, SITE, CLIMATE_ID, SEED, daymet, verify

def analyse():
    begin=time.perf_counter(); records=verify()
    grid, metadata, header=daymet(RAW/'daymet.csv')
    check, _, _=daymet(RAW/'daymet_check.csv')
    expected=(END-START+1)*365
    if len(grid)!=expected or not grid.groupby('year').size().eq(365).all(): raise ValueError('Daymet record count differs from 365 days per requested year')
    grid['date']=pd.to_datetime(grid.year.astype(str),format='%Y')+pd.to_timedelta(grid.yday-1,unit='D')
    if not grid.yday.between(1,365).all(): raise ValueError('Invalid Daymet yday')
    if grid.date.duplicated().any(): raise ValueError('Duplicate Daymet dates')
    grid['grid']=(grid.tmax+grid.tmin)/2
    grid.loc[(grid.tmax<grid.tmin)|~grid.tmax.between(-70,65)|~grid.tmin.between(-70,65),'grid']=np.nan
    # Independently retrieved one-day record (same provider, separate request).
    if len(check)!=1: raise ValueError('Expected one verification record')
    match=grid[(grid.year==check.year.iloc[0])&(grid.yday==check.yday.iloc[0])]
    if len(match)!=1 or not np.allclose(match[['tmax','tmin']].to_numpy(),check[['tmax','tmin']].to_numpy(),atol=1e-6,rtol=0): raise ValueError('Daymet independent value check failed')
    rows=[]
    for y in range(START,END+1):
        obj=json.loads((RAW/f'eccc_{y}.json').read_text())
        rows.extend(f['properties'] for f in obj['features'])
    obs=pd.DataFrame(rows)
    if obs.empty: raise ValueError('No station records returned')
    if not obs.CLIMATE_IDENTIFIER.astype(str).eq(CLIMATE_ID).all(): raise ValueError('Unexpected station ID')
    obs['date']=pd.to_datetime(obs.LOCAL_DATE.astype(str).str[:10],format='%Y-%m-%d')
    if obs.date.duplicated().any(): raise ValueError('Duplicate station dates; inspect the source, do not silently average')
    flags=obs.MEAN_TEMPERATURE_FLAG.fillna('').astype(str).str.strip().str.upper()
    obs['obs']=pd.to_numeric(obs.MEAN_TEMPERATURE,errors='coerce')
    obs.loc[~flags.isin(['','E'])|~obs.obs.between(-70,65),'obs']=np.nan
    # Retain explicitly estimated E values; exclude all other flags conservatively.
    all_dates=pd.date_range(f'{START}-01-01',f'{END}-12-31')
    combined=pd.DataFrame(index=all_dates).join(grid.set_index('date')[['grid']]).join(obs.set_index('date')[['obs']])
    quality=combined.groupby(combined.index.year).agg(expected=('grid','size'),grid_valid=('grid','count'),obs_valid=('obs','count'))
    quality['paired']=combined.dropna().groupby(lambda d:d.year).size().reindex(quality.index,fill_value=0)
    quality['eligible']=(quality.grid_valid>=.9*quality.expected)&(quality.obs_valid>=.9*quality.expected)
    years=quality.index[quality.eligible].tolist()
    if len(years)<5: raise ValueError(f'Only {len(years)} eligible common years; at least 5 required. Inspect coverage.')
    paired=combined.loc[combined.index.year.isin(years)].dropna().copy()
    if paired.empty or paired.obs.std()==0 or paired.grid.std()==0: raise ValueError('Insufficient variation for correlation')
    paired['error']=paired.grid-paired.obs
    yearly=paired.error.groupby(paired.index.year).agg(['sum','count'])
    rng=np.random.default_rng(SEED)
    idx=rng.integers(0,len(yearly),size=(2000,len(yearly)))
    draws=yearly['sum'].to_numpy()[idx].sum(axis=1)/yearly['count'].to_numpy()[idx].sum(axis=1)
    lo,hi=np.percentile(draws,[2.5,97.5])
    seasonal=paired.groupby(paired.index.month)[['obs','grid']].mean(); seasonal['bias']=seasonal.grid-seasonal.obs
    stat={'eligible_years':len(years),'paired_days':len(paired),'obs_mean_C':paired.obs.mean(),'grid_mean_C':paired.grid.mean(),'bias_C':paired.error.mean(),'bias_CI_low_C':lo,'bias_CI_high_C':hi,'pearson_r':paired.obs.corr(paired.grid),'RMSE_C':np.sqrt(np.mean(paired.error**2)),'May_Aug_obs_mean_C':paired.loc[paired.index.month.isin([5,6,7,8]),'obs'].mean(),'May_Aug_grid_mean_C':paired.loc[paired.index.month.isin([5,6,7,8]),'grid'].mean()}
    if not np.isfinite(list(stat.values())).all(): raise ValueError('Non-finite output statistics')
    if len(paired)!=quality.loc[years,'paired'].sum(): raise ValueError('Paired count check failed')
    out=ROOT/'results'; figdir=ROOT/'figures'; proc=ROOT/'data/processed'
    for p in (out,figdir,proc): p.mkdir(parents=True,exist_ok=True)
    pd.DataFrame([stat]).T.to_csv(out/'compare_table.csv',header=['value'])
    quality.to_csv(out/'year_completeness.csv',index_label='year'); seasonal.to_csv(out/'seasonal_cycle.csv',index_label='month')
    paired.to_csv(proc/'paired_temperature.csv',index_label='date')
    fig,ax=plt.subplots(1,2,figsize=(11,4))
    # Leave non-eligible years and missing days as gaps in the time series.
    plotdata=paired.reindex(all_dates)
    ax[0].plot(plotdata.index,plotdata.obs,lw=.65,label='ECCC'); ax[0].plot(plotdata.index,plotdata.grid,lw=.65,alpha=.8,label='Daymet')
    ax[0].set(xlabel='Date',ylabel='Daily mean temperature (°C)'); ax[0].legend(frameon=False)
    ax[1].scatter(paired.obs,paired.grid,s=4,alpha=.25); low=min(paired.obs.min(),paired.grid.min()); high=max(paired.obs.max(),paired.grid.max()); ax[1].plot([low,high],[low,high],'k--',lw=.8); ax[1].set(xlabel='ECCC (°C)',ylabel='Daymet (°C)',xlim=(low,high),ylim=(low,high),aspect='equal')
    fig.suptitle(f'Daymet V4 R1 vs ECCC | {SITE} | {years[0]}–{years[-1]}'); fig.tight_layout(); fig.savefig(figdir/'compare.png',dpi=200); plt.close(fig)
    fig,ax=plt.subplots(figsize=(7,3.6)); ax.plot(seasonal.index,seasonal.obs,'o-',label='ECCC'); ax.plot(seasonal.index,seasonal.grid,'s-',label='Daymet'); ax.set(xlabel='Month',ylabel='Mean temperature (°C)',xticks=range(1,13),title=f'Daymet V4 R1 vs ECCC | {SITE} | {years[0]}–{years[-1]}'); ax.legend(frameon=False); fig.tight_layout(); fig.savefig(figdir/'seasonal_cycle.png',dpi=200); plt.close(fig)
    station=json.loads((RAW/'station.json').read_text())['features'][0]
    elevation=re.search(r'Elevation\s*[:=]\s*(-?\d+(?:\.\d+)?)',metadata,re.I)
    dem=float(elevation.group(1)) if elevation else None
    try: st_elev=float(station['properties']['ELEVATION'])
    except (ValueError,KeyError,TypeError): st_elev=None
    facts={'station_properties':station['properties'],'station_coordinates':station['geometry']['coordinates'],'daymet_metadata':metadata,'daymet_header':header,'daymet_records':len(grid),'daymet_expected':expected,'station_records':len(obs),'station_expected':len(all_dates),'station_flag_counts':flags.value_counts().to_dict(),'valid_years':years,'first_paired_date':str(paired.index.min().date()),'last_paired_date':str(paired.index.max().date()),'independent_check':{'year':int(check.year.iloc[0]),'yday':int(check.yday.iloc[0]),'tmax_C':float(check.tmax.iloc[0]),'tmin_C':float(check.tmin.iloc[0]),'passed':True},'station_elevation_m':st_elev,'daymet_elevation_m':dem,'grid_minus_station_elevation_m':None if dem is None or st_elev is None else dem-st_elev}
    (out/'retrieval_checks.json').write_text(json.dumps(facts,indent=2,default=str),encoding='utf-8')
    # Generate the factual retrieval appendix for the data card; no fake dates/checksums.
    lines=['# Retrieval record (generated from actual raw files)','','```json',json.dumps(facts,indent=2,default=str),'```','','## Exact requests and SHA-256','']
    for r in records: lines.extend([f"### {r['file']}",f"- URL: {r['url']}",f"- UTC: {r['access_utc']}",f"- Client: {r['client']}",f"- SHA-256: `{r['sha256']}`",''])
    (ROOT/'DATA_CARD_RETRIEVAL.md').write_text('\n'.join(lines),encoding='utf-8')
    for name in ['results/compare_table.csv','figures/compare.png','figures/seasonal_cycle.png']:
        if not (ROOT/name).stat().st_size: raise ValueError(f'Empty output: {name}')
    print(pd.Series(stat).to_string()); print(f'Analysis finished in {time.perf_counter()-begin:.2f} seconds')
if __name__=='__main__': analyse()
