from faster_whisper import WhisperModel
from pathlib import Path
import json,sys
p=Path.cwd(); name=sys.argv[1]; model=WhisperModel('/tmp/lec-voice-whisper-small-en',device='cpu',compute_type='int8',cpu_threads=4,local_files_only=True)
segments,info=model.transcribe(str(p/(name+'.mp4')),language='en',vad_filter=True,beam_size=5)
output=[]
for seg in segments:
 output.append(dict(start=seg.start,end=seg.end,text=seg.text,avg_logprob=seg.avg_logprob,no_speech_prob=seg.no_speech_prob)); print(name,round(seg.end,1),flush=True)
(p/'media'/(name+'_english_asr.json')).write_text(json.dumps(output,indent=2))
