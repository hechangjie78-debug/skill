from pathlib import Path
from PIL import Image
import json,sys,shutil
p=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
plan=json.loads((p/'plan.json').read_text())
a=json.loads((p/'timing.json').read_text());dur=json.loads((p/'duration.json').read_text());intro=dur['intro'];total=dur['total']
from opening import prepare
opening_css,opening_html,opening_anim,opening_reveal=prepare(plan,p,a,intro,legacy_pointer=False)
W,H=620,455
rig_source = Path(__file__).resolve().parents[1] / 'assets' / 'teacher-rig.js'
rig_destination = p / rig_source.name
if rig_source != rig_destination:
 shutil.copyfile(rig_source, rig_destination)
# Real screenshots, cropped in CSS only. Source pixels and native Chinese UI are preserved.
def shot(name,file,crop,target,label,redactions=()):
 iw,ih=Image.open(p/'assets'/file).size;x,y,w,h=crop;s=min(W/w,H/h);ox=(W-w*s)/2-x*s;oy=(H-h*s)/2-y*s
 tx=50+ox+target[0]*s;ty=378+oy+target[1]*s
 masks=''.join(f'<i class="redact" style="left:{ox+rx*s}px;top:{oy+ry*s}px;width:{rw*s}px;height:{rh*s}px"></i>' for rx,ry,rw,rh in redactions)
 ht=f'<div id="{name}" class="shot"><div class="viewport" data-layout-allow-overflow><img src="assets/{file}" style="width:{iw*s}px;height:{ih*s}px;left:{ox}px;top:{oy}px">{masks}</div><div class="shotlabel" data-layout-allow-overlap>{label}</div></div>'
 return ht,(tx,ty)
# Each scene can reveal another real close-up while narration progresses.
configs=[r['shots'] for r in plan['scenes']]
heads=[(r['kicker'],r['headline'],r['emphasis']) for r in plan['scenes']]

css='''@font-face{font-family:CN;src:local("Noto Sans CJK SC");font-weight:400}@font-face{font-family:CN;src:local("Noto Sans CJK SC Bold");font-weight:700 900}*{box-sizing:border-box}html,body{margin:0;width:720px;height:1280px;overflow:hidden;background:#73dce6;font-family:CN,sans-serif;color:#183648}.scene{position:absolute;inset:0;overflow:hidden;background:#73dce6 url(sea.png) center/cover}.scene:not(:first-child){opacity:0}.content{width:100%;height:100%;padding:70px 38px 950px;display:flex;flex-direction:column;gap:20px;position:relative;z-index:2}.kicker{align-self:flex-start;padding:10px 21px;border:3px solid #183648;border-radius:35px;box-shadow:4px 5px #183648;background:#ffe34c;font-size:24px;font-weight:900}.headline{margin:2px 0 0;font-size:56px;font-weight:900;line-height:1.24;letter-spacing:-1px;text-shadow:2px 2px #fff9dd}.headline strong{display:block;color:#a62655}.board{position:absolute;left:32px;top:326px;width:656px;height:520px;background:#fff9dd;border:5px solid #183648;border-radius:25px;box-shadow:8px 9px #183648;overflow:hidden;z-index:2}.boardbar{font-size:22px;font-weight:700;padding:8px 17px;background:#ffe34c;border-bottom:3px solid #183648}.shot{isolation:isolate;position:absolute;left:13px;top:47px;width:620px;height:455px;background:#fff9dd}.shot:not(:first-of-type){opacity:0}.viewport{width:620px;height:455px;position:relative;overflow:hidden;background:#fff9dd}.viewport img{position:absolute;max-width:none}.shotlabel{position:absolute;left:0;top:-42px;width:620px;height:38px;padding:6px 4px;font-size:22px;white-space:nowrap;background:#ffe34c;z-index:10;line-height:1.3;font-weight:700;color:#183648;text-align:center}.redact{position:absolute;z-index:3;backdrop-filter:blur(12px);background:rgba(165,180,190,.72);border-radius:5px}.teacherGroup{position:absolute;inset:0;z-index:5;pointer-events:none}.tap{position:absolute;width:50px;height:50px;border:4px solid #a62655;border-radius:50%;transform:translate(-50%,-50%);opacity:0;z-index:4}.tap:after{content:"";position:absolute;inset:8px;border:3px solid #ffe34c;border-radius:50%}.note{position:absolute;left:38px;top:865px;width:644px;padding:12px 20px;border:3px solid #183648;border-radius:22px;box-shadow:4px 5px #183648;background:#ffe34c;font-size:26px;font-weight:900;line-height:1.4;z-index:6}.sourceNote{position:absolute;left:38px;bottom:20px;width:644px;font-size:20px;font-weight:700;line-height:1.4;color:#183648}.hero{position:absolute;inset:0;pointer-events:none}.intro .content{padding:80px 38px;align-items:center;text-align:center}.intro .headline{font-size:60px;margin-top:30px}.speech{position:absolute;bottom:110px;left:38px;right:38px;background:#ffe34c;border:4px solid #183648;border-radius:28px;padding:22px;font-size:44px;font-weight:900;text-align:center;box-shadow:7px 8px #183648}.bubble{position:absolute;bottom:-90px;border:3px solid #ffffffb0;background:#ffffff22;border-radius:50%}.closing{position:absolute;left:55px;top:750px;width:610px;padding:18px;background:#fff9dd;border:4px solid #183648;border-radius:18px;font-size:30px;font-weight:900;z-index:4;text-align:center}'''
css+=opening_css
parts=['<!doctype html><html lang="zh-CN"><head><meta charset="UTF-8"><script src="gsap.min.js"></script><script src="teacher-rig.js"></script><style>'+css+'</style></head><body>',f'<div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="720" data-height="1280">']
for j in range(len(a)+1):
 sid='intro' if j==0 else f's{j-1}';parts.append(f'<section id="{sid}" class="scene '+('intro' if j==0 else '')+'">')
 for n,(x,z) in enumerate([(16,35),(650,55),(570,24)]):parts.append(f'<i class="bubble" data-layout-ignore style="left:{x}px;width:{z}px;height:{z}px"></i>')
 if j==0:parts.append(f'<div class="content"><div class="kicker">海底小课堂</div><h1 class="headline">{plan.get('intro_title','海绵宝宝来支招！')}</h1></div><div class="hero" data-layout-ignore aria-hidden="true"></div><div class="speech">一天一个小技巧！</div>')
 else:
  k,h,s=heads[j-1];parts.append(f'<div class="content"><div class="kicker">{k}</div><h1 class="headline">{h}<strong>{s}</strong></h1></div><div class="board"><div class="boardbar"></div>')
  for z,c in enumerate(configs[j-1]):parts.append(shot(f'shot{j-1}-{z}',*c)[0])
  parts.append('</div><div class="teacherGroup" data-layout-ignore aria-hidden="true"></div>')
  for z,c in enumerate(configs[j-1]):
   xy=shot('',*c)[1];parts.append(f'<i class="tap" id="tap{j-1}-{z}" data-layout-ignore style="left:{xy[0]}px;top:{xy[1]}px"></i>')
  note=plan['scenes'][j-1]['note'];source=plan.get('source_note','')
  parts.append(f'<div class="note">{note}</div><div class="sourceNote">{source}</div>')
 if j==1:parts.append(opening_html)
 parts.append('</section>')
for j in range(len(a)+1):
 name='intro' if j==0 else f'v{j-1}';start=0 if j==0 else intro+a[j-1]['start']
 import subprocess
 duration=float(subprocess.check_output([shutil.which('ffprobe') or 'ffprobe','-v','quiet','-show_entries','format=duration','-of','csv=p=0',str(p/(name+'.mp3'))]))
 parts.append(f'<audio id="audio{j}" src="{name}.mp3" data-start="{start}" data-duration="{duration}" data-track-index="1"></audio>')
if (p/'cheer.wav').exists():parts.append(f'<audio id="music" src="cheer.wav" data-start="0" data-duration="{total}" data-track-index="2" data-volume=".25"></audio>')
parts.append('</div><script>window.__timelines=window.__timelines||{};const tl=gsap.timeline({paused:true});')
parts.append('const introTeacher = mountBikiniTeacher(document.querySelector("#intro .hero"), tl, {x:80, y:450, size:560});')
if intro >= 1.65:
 parts.append(f'introTeacher.greet(.55,{min(1.45,intro-.65)});')
parts.append('tl.from("#intro .kicker",{y:-30,opacity:0,duration:.4,ease:"back.out(1.5)"},.1);tl.from("#intro .headline",{scale:.8,opacity:0,duration:.5,ease:"power3.out"},.25);tl.from(".hero",{y:100,opacity:0,duration:.5,ease:"back.out(1.6)"},.2);tl.from(".speech",{scale:.8,opacity:0,duration:.4,ease:"sine.out"},.4);')
for j,d in enumerate(a):
 t=intro+d['start'];prev='#intro' if j==0 else f'#s{j-1}'
 parts.append(f'tl.to("{prev}",{{x:-720,duration:.34,ease:"power3.inOut"}},{t});tl.fromTo("#s{j}",{{x:720,opacity:1}},{{x:0,duration:.34,ease:"power3.inOut"}},{t});')
 for sel,vars,dt in [('.kicker','opacity:0,y:-20,duration:.35,ease:"back.out(1.5)"',.18),('.headline','opacity:0,y:22,duration:.4,ease:"power4.out"',.26),('.board','opacity:0,scale:.94,duration:.4,ease:"back.out(1.3)"',.4),('.teacherGroup','opacity:0,y:35,duration:.4,ease:"sine.out"',.4),('.note','opacity:0,x:-25,duration:.4,ease:"power2.out"',.6),('.sourceNote','opacity:0,duration:.4,ease:"sine.out"',.7)]:parts.append(f'tl.from("#s{j} {sel}",{{{vars}}},{(opening_reveal if j==0 and opening_reveal is not None and sel in [".board",".note",".sourceNote"] else t+dt)});')
 cs=configs[j]
 # Timing follows the spoken actions, with extra holds for multiple real screenshots.
 # Match visual annotations to the recorded lines. Editing a gesture leaves the audio intact.
 planned_phrases=plan['scenes'][j].get('phrases',[])
 phrases=[]
 for index,line in enumerate(d['phrases']):
  if index<len(planned_phrases):
   planned=planned_phrases[index]
   if 'gesture' in planned and planned.get('shot',0)==line['shot'] and planned['text']==line.get('text'):
    line={**line,'gesture':planned['gesture']}
  phrases.append(line)
 rig=f'teacher{j}'
 scene_end=t+d['duration']
 board_ready=opening_reveal if j==0 and opening_reveal is not None else t+.80
 look_at=min(board_ready, scene_end-.2)
 shots_phrases = [[q for q in phrases if q['shot']==z] for z in range(len(cs))]
 shot_starts = [t]+[t+max(.45,matches[0]['start']-.4) for matches in shots_phrases[1:]]
 last_action = t
 opened_both = False
 for z,c in enumerate(cs):
  matches=shots_phrases[z]
  delta=shot_starts[z]-t
  shot_end=shot_starts[z+1] if z+1<len(cs) else scene_end
  visible_at=max(board_ready, shot_starts[z]+.3) if z else board_ready
  (x,y)=shot('',*c)[1]
  gx=max(52,min(398,x-240))-420
  if z:
   parts.append(f'tl.to("#shot{j}-{z}",{{opacity:1,duration:.3,ease:"sine.inOut"}},{t+delta});tl.set("#shot{j}-{z-1}",{{opacity:0}},{t+delta+.3});')
   parts.append(f'{rig}.move({t + delta}, {gx});')
  else:
   parts.append(f'const {rig} = mountBikiniTeacher(document.querySelector("#s{j} .teacherGroup"), tl, {{shift:{gx}}});')
   parts.append(f'tl.set("#shot{j}-0",{{opacity:1}},{t});{rig}.look({look_at}, {x});')
  cues=sorted(t+q['cue'] for q in matches if q.get('tap',True)
              and not (j==0 and opening_reveal is not None and t+q['cue']<opening_reveal))
  for cue in cues:
   parts.append(f'tl.fromTo("#tap{j}-{z}",{{scale:.35,opacity:.95}},{{scale:1.2,opacity:0,immediateRender:false,duration:.85,ease:"power2.out"}},{cue});')
  point_cues=[cue for cue in cues if cue<shot_end]
  for k,cue in enumerate(point_cues):
   previous=cue-point_cues[k-1] if k else None
   following=point_cues[k+1]-cue if k+1<len(point_cues) else None
   follow=previous is not None and previous<=.72
   continue_pointing=following is not None and following<=.72
   lead=min(.56, max(.04, cue-max(visible_at, last_action)))
   if follow:
    lead=min(.24, previous*.65)
   end=min(cue+.47,shot_end)
   release_at=min(cue+.12,(cue+end)/2)
   point=dict(at=cue,x=x,y=y,lead=lead,releaseAt=release_at,end=end,
              follow=follow,continuePointing=continue_pointing)
   parts.append(f'{rig}.point({json.dumps(point)});')
   last_action=end if not continue_pointing else cue
  explanation_end = visible_at
  for q in matches:
   gesture=q.get('gesture','auto')
   if q.get('tap',True) or gesture=='hold':
    continue
   look_end=look_at+(.72 if gesture=='think' else .42) if z==0 else visible_at
   start=max(visible_at+.12,look_end,t+q['start']+.14,explanation_end)
   prior_cues=[cue for cue in cues if cue<start]
   if prior_cues:
    start=max(start,prior_cues[-1]+.47)
   next_cue=next((cue for cue in cues if cue>=start),shot_end)
   end=min(t+q['start']+q['duration'],next_cue-.56,shot_end-.24)
   room=end-start
   if room<.72:
    continue
   if gesture=='think':
    if room<1.10:
     continue
    action,span='think',min(1.75,room)
   elif room>=1.24 and (gesture=='open_both' or (gesture=='auto' and not opened_both)):
    action,span='openBoth',min(1.55,room)
    opened_both=True
   else:
    action,span='present',min(1.20,room)
   parts.append(f'{rig}.{action}({start}, {span});')
   explanation_end=start+span
   last_action=max(last_action,explanation_end)
 if j==len(a)-1 and phrases:
  final_voice_end=t+phrases[-1]['start']+phrases[-1]['duration']
  finish_at=max(final_voice_end-.12,last_action)
  time_left=scene_end-finish_at
  if time_left>=.4:
   wave='true' if time_left>=1.25 else 'false'
   parts.append(f'{rig}.finish({finish_at}, {min(time_left,1.55)}, {{wave:{wave}}});')
parts.extend(opening_anim)
# Mouth poses follow audible energy and close during the inserted viewing pauses.
import soundfile as sf,numpy as np
for j,row in enumerate(json.loads((p/'phrase-timing.json').read_text())):
 v,sr=sf.read(p/(row['name']+'.wav'));step=int(sr*.12);old=-1
 for n in range(0,len(v),step):
  rms=float(np.sqrt(np.mean(v[n:n+step]**2)));op=int(rms>.016 and (n//step)%3!=2)
  if op!=old:
   st=row['start']+n/sr
   rig='introTeacher' if j==0 else f'teacher{j-1}'
   parts.append(f'{rig}.mouth({st},{op});')
   old=op
parts.append(f'tl.fromTo(".bubble",{{y:0}},{{y:-1450,duration:7,stagger:.2,repeat:{int(total/7)},ease:"none"}},0);window.__timelines.main=tl;</script></body></html>')
(p/'index.html').write_text(''.join(parts));print('duration',total)
