"""Actual app icons orbit, decelerate and resolve to a topic image. No topic content baked in."""
import html,json,math

def prepare(plan,project,timing,intro,*,keep_topic_visible=False,legacy_pointer=True):
 cfg=plan.get('opening')
 if not cfg or cfg.get('enabled',True) is False:return '', '', [], None
 if not timing:raise ValueError('Opening requires a first topic scene')
 icons=cfg.get('icons',[])
 if not 3<=len(icons)<=12:raise ValueError('Provide 3–12 actual app icon images (9 recommended)')
 dense=len(icons)>7
 items=[{'file':cfg['theme_image'],'label':cfg['theme_label']}]+icons
 for item in items:
  path=(project/'assets'/item['file']).resolve()
  if not path.is_relative_to((project/'assets').resolve()) or not path.is_file():raise ValueError('Missing or invalid opening asset: '+item['file'])
 scene_start=intro+timing[0]['start'];first=timing[0]['phrases'][0]
 selection_lead=1.45
 default_reveal=first['start']+first['duration']-.1
 if dense:
  default_reveal=min(default_reveal,2.2+selection_lead)
 reveal=scene_start+float(cfg.get('reveal_at',default_reveal))
 span=reveal-scene_start
 if span<3 or reveal+.45>scene_start+timing[0]['duration']:raise ValueError('Allow >=3s for opening and a viewing hold before leaving first scene')
 end=scene_start+span-selection_lead;spin=end-scene_start
 css=''' .carousel{position:absolute;inset:0;z-index:8;pointer-events:none}.appCard{position:absolute;left:0;top:0;width:180px;height:180px;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:5px;transform-origin:50% 50%;filter:drop-shadow(0 9px 8px #18364844)}.appCard img{width:160px;height:160px;object-fit:contain}.appCard b{display:none;font-size:25px;color:#183648}#app0 img{width:290px;height:140px;object-fit:contain;background:white;border:3px solid white}#app0 b{display:block;background:#ffe34c;border:3px solid #183648;border-radius:20px;padding:6px 20px;white-space:nowrap}.todayTag{position:absolute;left:225px;top:370px;width:270px;text-align:center;border:4px solid #183648;background:#ffe34c;border-radius:30px;padding:9px;font-size:28px;font-weight:900;opacity:0}.chooseHint{position:absolute;left:130px;top:814px;width:460px;text-align:center;font-size:27px;font-weight:900;color:#183648}.selectRing{position:absolute;left:179px;top:506px;width:362px;height:163px;border:7px solid #ffe34c;border-radius:10px;box-shadow:0 0 0 5px #183648,0 0 28px #ffe34c;opacity:0}'''
 if dense:
  css+=' .appCard:not(#app0) img{width:108px;height:108px}'
 cards=''.join(f'<div class="appCard" id="app{i}" data-layout-ignore><img src="assets/{html.escape(item["file"],quote=True)}" alt="{html.escape(item["label"],quote=True)}"><b>{html.escape(item["label"])}</b></div>' for i,item in enumerate(items))
 markup='<div class="carousel" data-layout-ignore>'+cards+'<div class="selectRing"></div><div class="todayTag">今日主题已选中</div><div class="chooseHint">今天，解决哪个小问题？</div></div>'
 anim=[]
 if legacy_pointer:
  anim.append(f'tl.set("#s0 .rod,#s0 .grip",{{opacity:0}},0);tl.to("#s0 .rod,#s0 .grip",{{opacity:1,duration:.25}},{reveal});')
 for i in range(len(items)):
  frames=[]
  for n in range(81):
   u=n/80
   turns,ease=(1,1.55) if dense else (2,3)
   phase=math.tau*turns*(1-(1-u)**ease)+i*math.tau/len(items)
   depth=(math.cos(phase)+1)/2
   y=635-260*(1-depth) if dense else 560+90*(1-depth)
   scale=.62+.38*depth if dense else .48+.52*depth
   rotation=25 if dense else 38
   frames.append(dict(x=270+245*math.sin(phase),y=y,scale=scale,rotationY=-math.sin(phase)*rotation,opacity=.4+.6*depth,zIndex=round(depth*10),duration=spin/80 if n else 0))
  anim.append(f'tl.to("#app{i}",{{keyframes:{json.dumps(frames)},ease:"none"}},{scene_start});')
  if i:anim.append(f'tl.to("#app{i}",{{opacity:0,scale:.3,duration:.45,ease:"power2.in"}},{end});')
 anim.extend([f'tl.to("#app0",{{scale:1.18,y:505,duration:.4,ease:"back.out(1.2)"}},{end});',f'tl.to(".selectRing,.todayTag",{{opacity:1,duration:.25}},{end+.1});',f'tl.to(".chooseHint",{{opacity:0,duration:.25}},{end});'])
 if keep_topic_visible:
  anim.append(f'tl.to(".selectRing,.todayTag",{{opacity:0,duration:.20,ease:"sine.out"}},{reveal-.10});')
 else:
  anim.append(f'tl.to(".carousel",{{opacity:0,scale:1.15,duration:.35,ease:"power2.in"}},{reveal-.35});')
 return css,markup,anim,reveal
