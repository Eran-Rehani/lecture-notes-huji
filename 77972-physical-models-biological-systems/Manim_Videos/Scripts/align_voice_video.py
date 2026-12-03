"""Retime source video against matched words in the replacement soundtrack."""
import difflib,json,re,subprocess,sys
from pathlib import Path
p=Path(__file__).resolve().parent.parent; name=sys.argv[1]
def words(path):
 out=[]
 for row in json.loads(path.read_text()):
  tokens=re.findall(r'[a-z0-9]+',row['text'].lower()); n=len(tokens)
  out.extend((token,row['start']+(i+.5)*(row['end']-row['start'])/n) for i,token in enumerate(tokens))
 return out
def duration(path):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
a=words(p/'media'/f'{name}_english_asr.json'); b=words(p/'media'/f'{name}_OpenRouter_english_asr.json'); sm=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False); matched=[(a[i+k][1],b[j+k][1]) for i,j,n in sm.get_matching_blocks() for k in range(n)]
source=p/(name+'.mp4'); replacement=p/(name+'_OpenRouter.mp4'); oldend=duration(source); newend=duration(replacement); anchors=[(0.,0.)]
for x,y in matched:
 if x-anchors[-1][0]>=10 and y-anchors[-1][1]>=5 and oldend-x>=10 and newend-y>=5 and .35<(y-anchors[-1][1])/(x-anchors[-1][0])<3: anchors.append((x,y))
anchors.append((oldend,newend)); assert all(x1>x0 and y1>y0 for (x0,y0),(x1,y1) in zip(anchors,anchors[1:]))
filters=[]
for i,((x0,y0),(x1,y1)) in enumerate(zip(anchors,anchors[1:])):filters.append(f'[0:v]trim=start={x0}:end={x1},setpts=(PTS-STARTPTS)*{(y1-y0)/(x1-x0)}[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(len(anchors)-1))+f'concat=n={len(anchors)-1}:v=1:a=0[v]')
print('anchors',len(anchors),flush=True)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(source),'-i',str(replacement),'-filter_complex',';'.join(filters),'-map','[v]','-map','1:a:0','-map_metadata','-1','-map_chapters','-1','-c:v','libx264','-preset','ultrafast','-crf','18','-fps_mode','vfr','-c:a','copy',str(p/(name+'_OpenRouter_aligned.mp4'))],check=True)
