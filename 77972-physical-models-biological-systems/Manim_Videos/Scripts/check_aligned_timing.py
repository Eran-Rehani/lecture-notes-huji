"""Estimate alignment residual from automatically matched words and retiming anchors."""
import bisect,difflib,json,re,statistics,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
for name in sys.argv[1:]:
 def words(path):
  result=[]
  for row in json.loads(path.read_text()):
   t=re.findall(r'[a-z0-9]+',row['text'].lower());result.extend((w,row['start']+(i+.5)*(row['end']-row['start'])/len(t)) for i,w in enumerate(t))
  return result
 def duration(path):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
 a=words(root/'media'/f'{name}_english_asr.json');b=words(root/'media'/f'{name}_OpenRouter_english_asr.json');matcher=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False)
 pairs=[(a[i+k][1],b[j+k][1]) for i,j,n in matcher.get_matching_blocks() for k in range(n)];old=duration(root/f'{name}.mp4');new=duration(root/f'{name}_OpenRouter.mp4');anchors=[(0.,0.)]
 for x,y in pairs:
  if x-anchors[-1][0]>=10 and y-anchors[-1][1]>=5 and old-x>=10 and new-y>=5 and .35<(y-anchors[-1][1])/(x-anchors[-1][0])<3:anchors.append((x,y))
 anchors.append((old,new));xs=[x for x,y in anchors];error=[]
 for x,y in pairs:
  i=max(0,min(len(xs)-2,bisect.bisect_right(xs,x)-1));x0,y0=anchors[i];x1,y1=anchors[i+1];error.append(abs(y-(y0+(x-x0)*(y1-y0)/(x1-x0))))
 error.sort();print(name,'matched',len(error),'median',round(statistics.median(error),2),'p95',round(error[int(.95*(len(error)-1))],2),'max',round(max(error),2))
