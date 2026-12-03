"""Copy original chapter labels with times mapped to the retimed video."""
import bisect,difflib,json,re,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent; name=sys.argv[1]; mode=sys.argv[2]; source=root/f'{name}.mp4'; video=root/f'{name}_OpenRouter_{mode}.mp4' if mode!='base' else root/f'{name}_OpenRouter.mp4'
def duration(path):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
def words(path):
 out=[]
 for row in json.loads(path.read_text()):
  ts=re.findall(r'[a-z0-9]+',row['text'].lower());out.extend((w,row['start']+(i+.5)*(row['end']-row['start'])/len(ts)) for i,w in enumerate(ts))
 return out
old,new=duration(source),duration(video); anchors=[(0.,0.)]
if mode in ('aligned','final'):
 a=words(root/'media'/f'{name}_english_asr.json');b=words(root/'media'/f'{name}_OpenRouter_english_asr.json');m=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False)
 for i,j,n in m.get_matching_blocks():
  for k in range(n):
   x,y=a[i+k][1],b[j+k][1]
   if x-anchors[-1][0]>=10 and y-anchors[-1][1]>=5 and old-x>=10 and new-y>=5 and .35<(y-anchors[-1][1])/(x-anchors[-1][0])<3:anchors.append((x,y))
else:
 jobs=json.loads((root/'media/voice_jobs.json').read_text())[name];cursor=0.
 for i,(start,end,_) in enumerate(jobs):
  if i:anchors.append((start,cursor))
  cursor+=duration(root/'media'/('s3_'+name)/f'{i:03}.mp3')+.6
anchors.append((old,new)); xs=[x for x,y in anchors]
def transform(x):
 i=max(0,min(len(xs)-2,bisect.bisect_right(xs,x)-1));a,b=anchors[i];c,d=anchors[i+1];return b+(x-a)*(d-b)/(c-a)
chapters=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-of','json',str(source)]))['chapters']; assert chapters
lines=[';FFMETADATA1']
for i,ch in enumerate(chapters):
 begin=round(1000*transform(float(ch['start_time'])));end=round(1000*transform(float(ch['end_time'])));title=ch['tags']['title'].replace('\\','\\\\').replace('=','\\=').replace(';','\\;').replace('#','\\#')
 assert 0<=begin<end;lines.extend(['[CHAPTER]','TIMEBASE=1/1000',f'START={begin}',f'END={end}',f'title={title}'])
meta=root/'media'/f'{name}_retimed_chapters.ffmeta';meta.write_text('\n'.join(lines)+'\n')
subprocess.run(['ffmpeg','-y','-v','error','-i',str(video),'-f','ffmetadata','-i',str(meta),'-map','0:v:0','-map','0:a:0','-map_metadata','1','-map_chapters','1','-c','copy',str(root/f'{name}_OpenRouter_chapters.mp4')],check=True)
print(name,'chapters',len(chapters),flush=True)
