import ast,json,re,pathlib,subprocess
p=pathlib.Path.cwd(); s=p/'Scripts'; t=p/'Transcripts'; jobs={}
def duration(name): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p/name)]))
name='Lec02_Cell_Kinetics_and_Information'; story=json.loads((s/'lec02_story.json').read_text()); timing=json.loads((s/'lec02_timing.json').read_text()); jobs[name]=[(timing[b['key']]['start']/30,timing[b['key']]['end']/30,b['narration']) for c in story for b in c['beats']]
name='Lec03_Discrete_Distributions_and_Luria_Delbruck'; tree=ast.parse((s/(name+'.py')).read_text()); story=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='STORY'); texts=[b[2] for title,beats in story for b in beats]; times=json.loads((s/'lec03_timing.json').read_text()); assert len(texts)==len(times); jobs[name]=[(v['start']/30,v['end']/30,text) for v,text in zip(times,texts)]
name='Lec07_Stochastic_Kinetics'; tree=ast.parse((s/(name+'.py')).read_text()); timing=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='TIMING'); text=(t/(name+'_Transcript.md')).read_text(); paras=re.findall(r'^\*\*\d+:\d+\*\*\s+(.+)$',text,re.M); assert len(paras)==len(timing),(len(paras),len(timing)); jobs[name]=[(v['start']/30,v['end']/30,txt) for v,txt in zip(timing.values(),paras)]
name='77972_Lec05_First_Principles'; text=(t/(name+'_Transcript.md')).read_text(); matches=list(re.finditer(r'^## (\d+):(\d+) [^\n]+\n',text,re.M)); segments=[]
for i,m in enumerate(matches):
 start=int(m.group(1))*60+int(m.group(2)); end=(int(matches[i+1].group(1))*60+int(matches[i+1].group(2))) if i+1<len(matches) else duration(name+'.mp4'); content=text[m.end():matches[i+1].start() if i+1<len(matches) else len(text)].strip(); segments.append((start,end,content))
jobs[name]=segments
for name,items in jobs.items():
 assert all(a<b and txt.strip() for a,b,txt in items); print(name,len(items),'longest text',max(len(x[2]) for x in items),flush=True)
(p/'media/voice_jobs.json').write_text(json.dumps(jobs,indent=2))
