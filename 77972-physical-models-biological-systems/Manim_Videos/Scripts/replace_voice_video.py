import json,subprocess,pathlib,sys
p=pathlib.Path.cwd(); name=sys.argv[1]; items=json.loads((p/'media/voice_jobs.json').read_text())[name]; inputs=[]; filters=[]
for i,(start,end,_) in enumerate(items):
 f=p/'media'/('s3_'+name)/f'{i:03}.mp3'; assert f.exists(),f
 inputs+=['-i',str(f)]; duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(f)])); target=duration+0.6
 filters.append(f'[0:v]trim=start={start}:duration={end-start},setpts=(PTS-STARTPTS)*{target/(end-start)}[v{i}]')
 filters.append(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,apad=pad_dur=0.4[a{i}]')
filters.append(''.join(f'[v{i}]' for i in range(len(items)))+f'concat=n={len(items)}:v=1:a=0[v]')
filters.append(''.join(f'[a{i}]' for i in range(len(items)))+f'concat=n={len(items)}:v=0:a=1[a]')
subprocess.run(['ffmpeg','--y'] if False else ['ffmpeg','-y','-v','error','-i',str(p/(name+'.mp4')),*inputs,'-filter_complex',';'.join(filters),'-map','[v]','-map','[a]','-c:v','libx264','-preset','ultrafast','-crf','18','-fps_mode','vfr','-c:a','aac','-b:a','192k',str(p/(name+'_OpenRouter.mp4'))],check=True)
