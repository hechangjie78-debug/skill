/* Optional screenshot animations for the composition's paused GSAP timeline. */
(() => {
  function zoom(timeline, layer, { at, duration = 0.55, scale, focus, destination }) {
    const [focusX, focusY] = focus;
    const [destinationX, destinationY] = destination;
    timeline.to(layer, {
      x: destinationX - focusX * scale,
      y: destinationY - focusY * scale,
      scale,
      duration,
      ease: "power2.inOut",
    }, at);
  }

  function scroll(timeline, content, touch, {
    at, duration = 0.75, startY = 0, dragY, endY = dragY, settle = 0.25,
  }) {
    const release = at + duration;
    const movement = { duration, ease: "power2.inOut", immediateRender: false };
    timeline.fromTo(content, { y: startY }, { ...movement, y: dragY }, at);
    timeline.fromTo(touch, { y: 0, opacity: 1 }, { ...movement, y: dragY - startY }, at);
    timeline.to(touch, { opacity: 0, duration: 0.18, ease: "sine.out" }, release);
    if (endY !== dragY) {
      timeline.to(content, { y: endY, duration: settle, ease: "power2.out" }, release);
    }
  }

  function tap(timeline, ring, { at, x, y, duration = 0.36, afterState, stateDelay = 0.06 }) {
    timeline.fromTo(ring, { x, y, xPercent: -50, yPercent: -50, scale: 0.5, opacity: 1 }, {
      scale: 1.3, opacity: 0, duration, ease: "power2.out", immediateRender: false,
    }, at);
    if (afterState) {
      timeline.set(afterState, { opacity: 1 }, at + stateDelay);
    }
  }

  function compare(timeline, before, after, { at, duration = 0.25 }) {
    timeline.fromTo(after, { opacity: 0 }, {
      opacity: 1, duration, ease: "sine.inOut", immediateRender: false,
    }, at);
    timeline.set(before, { opacity: 0 }, at + duration);
  }

  window.BikiniShots = { zoom, scroll, tap, compare };
})();
