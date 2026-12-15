# 真实 App 轮转选题片头

口号结束后，真实 App 图标和本期主题图快速转一圈。前排放大，后排缩小变淡，接近选中时短暂减速。周围 App 退场，主题图留在中央，出现选中框和“今日主题已选中”，再接入教学板。人物在轮转入场前退到画面下方，给图标让出空间。保留海底背景与人物。图标保留原始标识和自带的背景。

## 素材

可直接复制本 skill `assets/app-icons/` 到项目 `assets/app-icons/`。默认轮转组用抖音、红果短剧、豆包、剪映、即梦 AI，再配微信、QQ、Chrome 和 WPS。真实图标的来源见该目录 sources.json。`framed-qq.svg`、`framed-wps.svg` 仅用 viewBox 裁去原始 PNG 的透明边距，内嵌原图像素。

主题图单独计入。脚本支持 3–12 个图标。用户指定其他 App 时按当期需求调整，密集布局仍需让图标依次经过前排。

选中项单独使用本期的 `theme_image`，配简短的 `theme_label`。用户指定主题图时，调用 `prepare(..., keep_topic_visible=True)` 保留同一个选中图层。教学板出现时，用约 0.6 秒把 `#app0` 移到教学板图片区域并等比放大，保留整张图和原有文字。图片落稳后，教鞭再指向图片边缘。每期使用该期素材，涉及隐私的主题图须在进入片头前处理。

## 配置和配音时点

plan.json 新增 opening：

```json
{
  "opening": {
    "enabled": true,
    "theme_image": "本期主题图片.png",
    "theme_label": "本期主题名",
    "icons": [
      {"file": "app-icons/real-wechat.png", "label": "微信"},
      {"file": "app-icons/framed-qq.svg", "label": "QQ"},
      {"file": "app-icons/real-chrome.png", "label": "Chrome"},
      {"file": "app-icons/framed-wps.svg", "label": "WPS"},
      {"file": "app-icons/real-douyin.png", "label": "抖音"},
      {"file": "app-icons/real-hongguo.png", "label": "红果短剧"},
      {"file": "app-icons/real-doubao.png", "label": "豆包"},
      {"file": "app-icons/real-jianying.png", "label": "剪映"},
      {"file": "app-icons/real-jimeng.png", "label": "即梦 AI"}
    ]
  }
}
```

文件名相对于项目 assets/。`build.py` 自动调用同目录 opening.py。

轮转从第一主题场景开始，与该场景第一句“今天讲的是……”同步。使用 8 个及以上图标时，默认最多用 2.2 秒转完一圈，随后留约 1.45 秒选中并接图。默认在首句接近结束时接入教学板，首句较长时按快转节奏提前接图。若需配合本期配音微调，`opening.reveal_at` 指定从第一主题场景开头到接图的秒数，包含轮转和选中段。开场窗口至少 3 秒，接图后还要为原图留观看时间。

第一句用于引出主题，tap=false；具体动作放后面的短句，在图出现之后讲。轮转期间正文教学板、说明、教鞭和点击圈隐藏，人物可继续讲解。不要让主题截图还没入场，教鞭就在空中点。图标数量和选中主题均参数化，不固定软件列表、场景数或原视频总时长。

在关键帧检查：图标是真实图片且没有底板；旋转前后大小有变化；停下时本期主题在中心；无残留 App 挡住选中图；接图无闪烁，教鞭不挡文字。仍以全片约一分钟为目标，缩减正文重复内容来容纳片头，不加速配音硬塞。
