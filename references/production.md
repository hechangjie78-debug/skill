# 生成与复用

## 资源与环境

新建独立项目目录，复制本 skill `assets/` 内 sea.png、sponge.png、gsap.min.js 到项目根目录；主题相关图片放项目 assets/，新写 DESIGN.md、文案.txt、素材来源记录。不复制来源项目的截图、文案或教学步骤。

按 [workflow.md](workflow.md) 安排 creative 的视觉与节奏规划、animation 的动作实现，以及 CLI 的初始化/检查/导出。需要 HTML 技术契约时读取可用的 HyperFrames 技能。本 skill 的脚本用于复用这套布局和声音：

```
python /ABS/SKILL/scripts/voice.py /ABS/PROJECT
python /ABS/SKILL/scripts/build.py /ABS/PROJECT
```

Python 需要 numpy、soundfile、sherpa-onnx（已验证1.13.8）、Pillow；PATH 需要 ffmpeg、ffprobe。脚本执行前检查依赖，不假设系统 python/node 在 PATH。桌面内置运行时可由 workspace dependencies 工具发现。现有本机模型目录 `/home/hcj/ai/voice-clone`，也可用 `BIKINI_VOICE_MODELS` 指定：

- sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/{encoder.int8.onnx,decoder.int8.onnx,tokens.txt,lexicon.txt,espeak-ng-data/}
- vocos_24khz.onnx

只用模型原生 lexicon，不混用其他词典。模型未打包进 skill；不可假装缺失的模型已可用。可用已配置的语音服务代替；服务需要登录且无法继续时说明具体限制，不反复引导没有账号的用户登录。任何替代声音要符合用户当次偏好。

`assets/voice-reference.wav` 及同名 json 是纯通用讲解词的 AI 音色参考，不是官方配音录音。voice.py 按每个短句合成，以默认 atempo=0.8 保持原音高，规范化音量，插入停顿。可在 plan 中调整 voice_speed；先减少内容，不强求固定句数或固定场景数。生成时保存短句文本缓存，修改台词必须重新合成对应短句。

新一期先选一句具代表性的操作口播，用确认过的音色和语速试录。试听句内停顿和操作词，在手机大小的画幅里看字幕能否顺着读完。样句可直接复用到正式配音。按实测时长排镜，给页面落稳、点按反馈和结果阅读留时间。时长不足时先压缩重复解释与镜头。

## plan.json 数据契约

脚本读取项目 plan.json：

- `intro_title`：开场标题，可省略。
- `intro_phrases`：开场短句数组，默认第一句“一天一个小技巧！”。
- `voice_speed`：可选，默认0.8。
- `source_note`：画面底部简短提示，可为空，不用固定素材免责声明替代真正审核。
- `scenes`：主题场景数组，数量随内容决定。每项包含 `kicker`、`headline`、`emphasis`、`note`、`shots`、`phrases`。
- 每个 `shots` 元素是五项数组：`[相对assets文件名,[裁切x,y,w,h],[目标x,y],图上说明,[[遮罩x,y,w,h],...]]`。坐标为原图像素，所有素材先查看后测量。
- 每个短句对象：`text`（中文台词）、`shot`（从0开始的截图索引）、`cue_fraction`（0到1之间的操作提示位置，默认0.7）、`tap`（是否点击，默认true，介绍/过渡句用false）。每张图至少有一个对应短句；每个引用的索引必须存在。已有 `tap: false` 的短句可增设 `gesture`，选 `think`（托腮）、`open_both`（双手摊开）、`present`（单手介绍）或 `hold`（停稳）。只改 `gesture` 时只需重新构建画面。

voice.py 生成 intro.wav/mp3、v0.wav/mp3 等、phrase-timing.json、timing.json、duration.json。build.py 读取这些及 plan.json，生成 index.html，并把角色组件 teacher-rig.js 复制到项目根目录。不要手写与实际音频不一致的时长。

`cue_fraction` 是短句中的初排位置，不保证对应操作词。听/核对配音后调整短句 cue 或拆成更短句，让操作点确实与声音一致。图片、教鞭与遮罩用同一时间表。产物脚本不会替你审核素材事实或说明文字。

## 角色组件用法

默认构建在有余量的片头安排一次左手招呼。实操按实测音频安排看板、握杆和点按。每个场景第一次够长的非点击解说可用双手摊开，后续用单手或停稳。提问或过渡可指定托腮。动作时间不足时缩小或省去手势，点击和读图优先。独立片尾按语气选择点头、挥手或轻跳。

自制竖屏段落时，把 `teacher-rig.js` 放进项目，与 GSAP 一起加载。用 `mountBikiniTeacher(element, tl, {x, y, size, sprite})` 挂到覆盖当前 720×1280 画面的容器，`x`、`y` 是角色框左上角，`size` 是边长，`sprite` 指向项目内的双帧角色图。使用现有暂停时间线。点按目标用画布坐标，时间用秒。

- `look(at, targetX)` 眨眼后朝板框看。需要移动角色时，用 `move(at, shift)` 设相对原位置的横向偏移。
- `point({at, x, y, lead, releaseAt, end})` 在 `at - lead` 起手、`at` 到位，从 `releaseAt` 开始收手，在 `end` 结束。留出给观众看操作提示的时间。
- `greet(at, duration)` 左手招呼，`think(at, duration)` 托腮看板。两者可从约 1.4–1.8 秒起排。
- `present(at, duration)` 单手介绍，`openBoth(at, duration)` 双手摊开。双手动作可从约 1.3–1.6 秒起排。
- `finish(at, duration, {wave: true})` 回看、点头或随停留时间挥手。活泼的独立片尾可用 `hop(at, duration)` 轻跳，约 1.2 秒，核对最高点。
- `place(at, duration, {x, y, size})` 调角色位置与尺寸。新位置下按真实画面复核教鞭落点。
- `mouth(at, open)` 由实际配音驱动，`open` 传 0 或 1，停顿闭嘴。

## 检查和导出

用 HyperFrames lint/check/inspect 等可用检查，选择开场、局部放大、关键点击、引入例子、结尾时刻查看截图，修复实际遮挡和布局问题后再 render。BGM 可选：有时创建项目 cheer.wav，build.py 才会加入低音量第二轨。输出 H.264/AAC，导出后 ffprobe 核对时长和流，ffmpeg 完整解码验证。交付实际导出的 MP4 和本期文案。

## 默认片头配置

制作新一期时先按 [opening.md](opening.md) 填写 plan.opening，并复制实际 App 图标。`scripts/build.py` 调用 `scripts/opening.py`，按首句配音长度自动安排轮转、减速、选中与接图。用户要求省略时设 enabled=false；缺失配置用于兼容早期项目，不代表新一期可以遗漏默认片头。
