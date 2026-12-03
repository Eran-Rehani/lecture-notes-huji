import json,urllib.request,urllib.error,pathlib,time,sys
p=pathlib.Path.cwd(); jobs=json.loads((p/'media/voice_jobs.json').read_text()); key=pathlib.Path.home().joinpath('.config/codex/openrouter.key').read_text().strip()
for name,items in jobs.items():
 out=p/'media'/('s3_'+name); out.mkdir(exist_ok=True)
 for i,(_,_,text) in enumerate(items):
  dest=out/f'{i:03}.mp3'
  if dest.exists() and dest.stat().st_size>1000: continue
  body={'model':'fish-audio/s3-pro:free','input':text,'response_format':'mp3','provider':{'only':['fish-audio'],'allow_fallbacks':False}}
  req=urllib.request.Request('https://openrouter.ai/api/v1/audio/speech',data=json.dumps(body).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(req,timeout=180) as response: audio=response.read()
  except urllib.error.HTTPError as e: print('STOP',name,i,'HTTP',e.code,e.read(500).decode(errors='replace'),flush=True); sys.exit(1)
  if len(audio)<1000: raise RuntimeError('Audio response too short')
  dest.write_bytes(audio); print(name,i+1,'of',len(items),flush=True)
