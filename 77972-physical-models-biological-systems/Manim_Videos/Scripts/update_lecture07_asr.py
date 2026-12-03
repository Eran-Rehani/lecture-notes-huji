"""Update unchanged ASR timings and transcribe the two regenerated clips."""
import json,subprocess
from pathlib import Path
from faster_whisper import WhisperModel
p=Path.cwd();name='Lec07_Stochastic_Kinetics';folder=p/'media'/('s3_'+name); rows=json.loads((p/'media'/f'{name}_OpenRouter_before_dash_fix_english_asr.json').read_text()); jobs=json.loads((p/'media/voice_jobs.json').read_text())[name]; changed={2,14}
def duration(path):return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))+.6
old=[];new=[];a=b=0.
for i in range(len(jobs)):
 old.append(a);new.append(b);a+=duration(folder/(f'{i:03}.dash-backup.mp3' if i in changed else f'{i:03}.mp3'));b+=duration(folder/f'{i:03}.mp3')
old.append(a); new.append(b);output=[]
for row in rows:
 middle=(row['start']+row['end'])/2
 i=next((i for i in range(len(jobs)) if old[i]<=middle<old[i+1]),len(jobs)-1)
 if i in changed:continue
 row['start']+=new[i]-old[i];row['end']+=new[i]-old[i];output.append(row)
m=WhisperModel('/tmp/lec-voice-whisper-small-en',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
for i in sorted(changed):
 seg,_=m.transcribe(str(folder/f'{i:03}.mp3'),language='en',vad_filter=False,beam_size=5)
 for s in seg:output.append(dict(start=new[i]+.2+s.start,end=new[i]+.2+s.end,text=s.text,avg_logprob=s.avg_logprob,no_speech_prob=s.no_speech_prob))
output.sort(key=lambda r:r['start']);(p/'media'/f'{name}_OpenRouter_english_asr.json').write_text(json.dumps(output,indent=2));print('updated',len(output),'segments')
