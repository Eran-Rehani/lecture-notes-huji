"""Estimate timing differences using matched words in automatic transcripts."""
import difflib,json,re,statistics,sys
from pathlib import Path
p=Path(__file__).resolve().parent.parent; name=sys.argv[1]
def words(path):
 rows=json.loads(path.read_text()); out=[]
 for row in rows:
  tokens=re.findall(r'[a-z0-9]+',row['text'].lower()); n=len(tokens)
  out.extend((token,row['start']+(i+.5)*(row['end']-row['start'])/n) for i,token in enumerate(tokens))
 return out
src=words(p/'media'/f'{name}_english_asr.json'); dst=words(p/'media'/f'{name}_OpenRouter_english_asr.json'); matcher=difflib.SequenceMatcher(None,[x[0] for x in src],[x[0] for x in dst],autojunk=False)
matched=[(src[i+k][1],dst[j+k][1]) for i,j,n in matcher.get_matching_blocks() for k in range(n)]
jobs=json.loads((p/'media/voice_jobs.json').read_text())[name]; out=0.; idx=0; offsets=[]
for seg,(start,end,_) in enumerate(jobs):
 f=p/'media'/('s3_'+name)/f'{seg:03}.mp3'
 import subprocess
 length=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)]))+.6
 while idx<len(matched) and matched[idx][0]<end:
  x,y=matched[idx]; predicted=out+(x-start)*length/(end-start); offsets.append(predicted-y); idx+=1
 out+=length
if not offsets: raise RuntimeError('No matched words')
s=sorted(abs(x) for x in offsets); print(name,'matched words:',len(s),'median abs offset:',round(statistics.median(s),2),'s, 95th percentile:',round(s[int(.95*(len(s)-1))],2),'s, maximum:',round(max(s),2),'s')
