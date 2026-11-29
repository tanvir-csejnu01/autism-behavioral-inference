"""Export provisional published reference intervals by split. Not independent human verification."""
from pathlib import Path
import pandas as pd
D=Path(__file__).resolve().parents[1]/'data'
s=pd.read_csv(D/'dataset_splits.csv');e=pd.read_csv(D/'behavior_events.csv')
for part in ('development','test'):
 ids=set(s.loc[s.split.eq(part),'video_id'])
 x=e[e.video_id.isin(ids)&e.dataset.isin(['StimASD','SSBD'])&e.interval_valid.fillna(False)].copy()
 x.to_csv(D/f'{part}_provisional_reference_events.csv',index=False)
 print(part,':',len(x),'provisional published events; human review still required')
