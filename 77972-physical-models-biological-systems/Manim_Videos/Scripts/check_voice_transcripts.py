"""Compare generated speech transcripts against the narration submitted to TTS."""
import difflib,json,re,sys
from pathlib import Path
root=Path(__file__).resolve().parent.parent
jobs=json.loads((root/'media/voice_jobs.json').read_text())
for name in sys.argv[1:]:
 text=' '.join(row[2] for row in jobs[name]); path=root/'media'/f'{name}_OpenRouter_english_asr.json'
 heard=' '.join(row['text'] for row in json.loads(path.read_text()))
 tokenize=lambda s: re.findall(r'[a-z0-9]+',s.lower())
 ref,hyp=tokenize(text),tokenize(heard); matcher=difflib.SequenceMatcher(None,ref,hyp,autojunk=False)
 print(f'{name}: {len(ref)} source words, {len(hyp)} recognised words, similarity {matcher.ratio():.3f}')
 for tag,a,b,c,d in sorted(matcher.get_opcodes(),key=lambda x:x[2]-x[1] if x[0] in ('delete','replace') else 0,reverse=True)[:5]:
  print(f'  {tag}:', ' '.join(ref[a:b])[:100],'=>',' '.join(hyp[c:d])[:100])
