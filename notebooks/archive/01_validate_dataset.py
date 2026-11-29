"""CS551 dataset validation and local video readiness check. Run in Colab after mounting Drive."""
from pathlib import Path
import pandas as pd
DATA=Path(__file__).resolve().parents[1]/'data'
v=pd.read_csv(DATA/'videos.csv'); e=pd.read_csv(DATA/'behavior_events.csv'); s=pd.read_csv(DATA/'dataset_splits.csv')
assert v.video_id.is_unique and e.event_id.is_unique
assert e.video_id.isin(v.video_id).all()
assert s.video_id.is_unique and set(s.video_id)==set(v.video_id)
assert s.groupby('split_group').split.nunique().max()==1
print('Videos:',len(v),'Events:',len(e))
print('Sources:',v.dataset.value_counts().to_dict())
print('Splits:',s.split.value_counts().to_dict())
print('Eligible events:',int(e.evaluation_eligible.sum()))
inter=v[v.dataset=='Interview'].copy()
inter['file_exists']=inter.local_video_path.fillna('').apply(lambda x:Path(x).is_file())
print('Interview paths found:',int(inter.file_exists.sum()),'/',len(inter))
inter[['video_id','local_video_path','file_exists']].to_csv(DATA/'interview_path_check.csv',index=False)
