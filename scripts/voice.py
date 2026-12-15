from pathlib import Path
import json,subprocess,sys,os,shutil,numpy as np,soundfile as sf,sherpa_onnx
p=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd();plan=json.loads((p/'plan.json').read_text());skill=Path(__file__).resolve().parents[1];model_root=Path(os.environ.get('BIKINI_VOICE_MODELS','/home/hcj/ai/voice-clone'));m=model_root/'sherpa-onnx-zipvoice-distill-int8-zh-en-emilia'
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(zipvoice=sherpa_onnx.OfflineTtsZipvoiceModelConfig(tokens=str(m/'tokens.txt'),encoder=str(m/'encoder.int8.onnx'),decoder=str(m/'decoder.int8.onnx'),data_dir=str(m/'espeak-ng-data'),lexicon=str(m/'lexicon.txt'),vocoder=str(model_root/'vocos_24khz.onnx')),num_threads=6,provider='cpu'))
tts=sherpa_onnx.OfflineTts(c);ref,sr=sf.read(skill/'assets/voice-reference.wav',dtype='float32');g=sherpa_onnx.GenerationConfig();g.reference_audio=ref;g.reference_sample_rate=sr;g.reference_text=json.loads((skill/'assets/voice-reference.json').read_text())['text'];g.num_steps=8;g.extra['min_char_in_sentence']='30'
groups=[[(q['text'],q.get('shot',0),q.get('cue_fraction',.7)) for q in plan['intro_phrases']]]+[[ (q['text'],q.get('shot',0),q.get('cue_fraction',.7)) for q in scene['phrases']] for scene in plan['scenes']]
rows=[];absolute=0
for j,group in enumerate(groups):
 name='intro' if j==0 else f'v{j-1}';samples=[np.zeros(int(.85*24000))];pos=.85;phr=[]
 for k,(text,shot,frac) in enumerate(group):
  raw=p/f'phrase-{j}-{k}.wav';slow=p/f'phrase-{j}-{k}-slow.wav'
  meta=raw.with_suffix('.txt')
  if not raw.exists() or not meta.exists() or meta.read_text()!=text:
   print('GENERATE',j,k,text,flush=True);audio=tts.generate(text,g);sf.write(raw,audio.samples,audio.sample_rate);meta.write_text(text)
  subprocess.run([shutil.which('ffmpeg') or 'ffmpeg','-v','error','-y','-i',str(raw),'-af',f"atempo={plan.get('voice_speed',.8)},loudnorm=I=-16:TP=-1.5:LRA=9",'-ar','24000','-ac','1',str(slow)],check=True)
  v,_=sf.read(slow,dtype='float32');du=len(v)/24000;phrase_plan=(plan['intro_phrases'] if j==0 else plan['scenes'][j-1]['phrases'])[k];phr.append(dict(tap=phrase_plan.get('tap',True),text=text,start=pos,duration=du,shot=shot,cue=pos+du*frac));samples.append(v);gap=.8 if k==len(group)-1 else .6;samples.append(np.zeros(int(gap*24000)));pos+=du+gap
 sf.write(p/(name+'.wav'),np.concatenate(samples),24000)
 subprocess.run([shutil.which('ffmpeg') or 'ffmpeg','-v','error','-y','-i',str(p/(name+'.wav')),'-q:a','2',str(p/(name+'.mp3'))],check=True)
 rows.append(dict(name=name,start=absolute,duration=pos,phrases=phr,text=''.join(x['text'] for x in phr)));absolute+=pos
 (p/'phrase-timing.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
intro=rows[0]['duration'];(p/'timing.json').write_text(json.dumps([dict(r,start=r['start']-intro) for r in rows[1:]],ensure_ascii=False,indent=2));(p/'duration.json').write_text(json.dumps(dict(intro=intro,total=absolute)));print('DONE',absolute,flush=True)
