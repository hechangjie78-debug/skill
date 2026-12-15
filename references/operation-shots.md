# 实操镜头模板

需要自定义 HyperFrames 实操段时，把 [operation-shots.js](../assets/operation-shots.js) 复制到项目，放在 `gsap.min.js` 后加载。在项目现有的暂停时间线上调用 `window.BikiniShots`。常规截图切换仍可从 [plan.json](production.md#planjson-数据契约) 构建。自定义镜头沿用本期黄板、人物、字幕和音色。

| 观众要看什么 | 模板 | 镜头安排 |
| --- | --- | --- |
| 小按钮或局部变化 | `zoom` 局部放大 | 先交代按钮所在区域，再放大。留下定位需要的标题或邻近控件，落稳后指向或点击。 |
| 列表较下方的入口 | `scroll` 带手势的滚动 | 把固定栏和列表拆成独立图层，裁切视口只移动列表。触点跟随拖动，松手后列表可继续滑一小段，停稳后再点目标。 |
| 点一下或连点几个 | `tap` 点击反馈 | 每次点击使用独立的圈，按口播落点给反馈。可选传入关闭态或开启态的局部原图，点出反馈后更新对应控件。 |
| 操作前后的结果 | `compare` 同位置对照 | 两张原图用同一裁切和比例对齐，切到结果后停留。需要并排对照时，两张图各保留判断变化所需的上下文。 |

## 接入示例

- `imageLayer` 和 `list` 属于裁切视口。`imageLayer` 放在视口原点，使用 `transform-origin: 0 0`。`focus` 是截图完成基础排版后、局部放大前的坐标，`destination` 是视口内的目标位置。只有点击圈使用画布坐标。
- `touch` 预先放在手势起点。`ring` 放在画布原点，使用 `position: absolute; left: 0; top: 0`，把触点和圈的初始 `opacity` 设为 `0`。`dragY` 和 `endY` 是列表的绝对位移，负值让列表向上走并露出下方内容。
- `afterState` 使用从真实结果图裁出的控件片段，位于原控件正上方，初始 `opacity: 0`。需要对照时，把 `afterImage` 放在 `beforeImage` 上方，初始 `opacity: 0`。涉及敏感内容的完整图和局部图一起脱敏。

```js
// 各镜头独立选用。时间、坐标和距离来自本期素材与配音。
BikiniShots.zoom(tl, imageLayer, {
  at: zoomTime, scale: 1.25, focus: [buttonX, buttonY], destination: [visibleX, visibleY],
});
BikiniShots.scroll(tl, list, touch, {
  at: swipeTime, startY: 0, dragY: -240, endY: -315,
});
BikiniShots.tap(tl, ring, {
  at: clickTime, x: canvasX, y: canvasY, afterState,
});
BikiniShots.compare(tl, beforeImage, afterImage, { at: resultTime });
```

教鞭尖和点击圈用同一个画布落点。放大或滚动结束后，用新的变换位置换算目标。依次查看动作前、触发帧和结果帧，并在预览中拖回动作前确认圈和结果图恢复到初始状态。
