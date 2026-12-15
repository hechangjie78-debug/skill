/* Sea-classroom character. Coordinate and time inputs use the parent composition's pixels and seconds. */
(() => {
  let nextId = 0;
  const mix = (a, b, t) => a + (b - a) * t;

  // Each outline uses the same contour order: wrist, thumb, three fingers, wrist.
  const palms = {
    relaxed: {
      outline: `M -8 6 C -8 0 -12 -6 -16 -10
        C -23 -13 -29 -19 -29 -26 C -30 -33 -24 -37 -19 -31 C -17 -29 -15 -25 -12 -24
        C -16 -32 -20 -39 -17 -44 C -15 -50 -8 -49 -5 -43 C -2 -38 -2 -34 0 -31
        C 0 -37 3 -45 8 -48 C 15 -51 19 -47 17 -41 C 15 -35 13 -32 13 -27
        C 17 -31 21 -37 25 -38 C 31 -40 35 -35 31 -30 C 28 -24 25 -21 23 -19
        C 25 -14 23 -11 19 -8 C 15 -5 11 -5 9 -2 C 8 1 8 4 8 6`,
      crease: "M -12 -24 Q -5 -20 -5 -13 M 2 -24 Q 12 -26 21 -23",
    },
    grip: {
      outline: `M -8 6 C -8 0 -10 -5 -16 -9
        C -24 -12 -29 -18 -29 -25 C -29 -32 -24 -36 -18 -34 C -14 -32 -11 -31 -9 -30
        C -13 -36 -12 -42 -8 -46 C -4 -50 3 -49 6 -44 C 8 -40 7 -36 7 -34
        C 9 -39 13 -44 17 -44 C 23 -45 26 -40 25 -35 C 24 -31 22 -28 22 -25
        C 25 -28 27 -31 30 -30 C 36 -29 37 -24 33 -19 C 30 -15 26 -13 23 -12
        C 24 -10 21 -8 18 -6 C 14 -5 10 -5 9 -2 C 8 1 8 4 8 6`,
      crease: "M -11 -31 Q 6 -36 7 -25 M 7 -24 Q 4 -17 -7 -16",
    },
    open: {
      outline: `M -8 6 C -8 0 -12 -7 -16 -12
        C -23 -15 -32 -22 -36 -30 C -39 -38 -34 -44 -28 -39 C -23 -35 -19 -31 -15 -31
        C -17 -40 -21 -54 -18 -62 C -16 -70 -8 -70 -6 -62 C -4 -54 -3 -45 -2 -38
        C -2 -50 -1 -61 1 -72 C 2 -80 12 -80 13 -71 C 14 -62 11 -48 10 -38
        C 15 -47 18 -57 22 -63 C 28 -70 36 -65 34 -57 C 32 -48 28 -41 26 -34
        C 27 -26 26 -19 21 -12 C 16 -7 11 -8 9 -3 C 8 1 8 4 8 6`,
      crease: "M -15 -31 Q -8 -27 -7 -20 M -2 -34 Q 10 -37 22 -30",
    },
  };
  const softerPalm = (amount) => ({
    outline: gsap.utils.interpolate(palms.open.outline, palms.relaxed.outline, amount),
    crease: gsap.utils.interpolate(palms.open.crease, palms.relaxed.crease, amount),
  });
  const halfOpenPalm = softerPalm(.40);
  const leftRest = {
    leftElbowX: 50, leftElbowY: 259, leftWristX: 86, leftWristY: 291,
    leftWristAngle: 125, leftFace: .87,
  };

  window.mountBikiniTeacher = function mountBikiniTeacher(container, timeline, {
    x = 412, y = 935, size = 280, shift = 0, sprite = "sponge.png",
  } = {}) {
    const prefix = `bikini-teacher-${++nextId}`;
    container.innerHTML = `
      <svg viewBox="0 0 720 1280" aria-hidden="true"
        style="position:absolute;inset:0;width:720px;height:1280px;overflow:visible">
        <g data-part="pointer" opacity="0">
          <line data-part="rod-outline" stroke="#183648" stroke-width="7" stroke-linecap="round"/>
          <line data-part="rod-color" stroke="#f9c74c" stroke-width="2.8" stroke-linecap="round"/>
          <circle data-part="rod-tip" r="5" fill="#ffe34c" stroke="#183648" stroke-width="2"/>
        </g>
        <g data-part="frame" transform="translate(${x + shift} ${y}) scale(${size / 500})">
    <defs>
      <image id="${prefix}-sprite-closed" href="${sprite}" width="1000" height="500"/>
      <image id="${prefix}-sprite-open" href="${sprite}" x="-500" width="1000" height="500"/>
      <mask id="${prefix}-body-cut" maskUnits="userSpaceOnUse" x="0" y="0" width="500" height="500">
        <rect width="500" height="500" fill="white"/>
        <path d="M405 83 H486 V272 H399 V256 L396 254 Q397 243 407 232 L423 240 L425 207 H405 Z" fill="black"/>
        <path d="M28 232 H73 L80 225 Q91 228 95 249 L77 257 L115 278 Q131 275 138 292
          Q144 308 127 330 L111 340 H28 Z M95 369 H239 V500 H95 Z M239 362 H403 V500 H239 Z" fill="black"/>
      </mask>
      <clipPath id="${prefix}-left-leg"><rect x="95" y="367" width="144" height="133"/></clipPath>
      <clipPath id="${prefix}-right-leg"><rect x="239" y="359" width="164" height="141"/></clipPath>
      <clipPath id="${prefix}-mouth-cut"><rect x="165" y="153" width="183" height="124" rx="36"/></clipPath>
      <clipPath id="${prefix}-lid-left">
        <path d="M175 147 C170 130 173 106 184 91 C195 75 215 71 229 76 C252 82 266 103 265 126 C265 149 248 170 227 170 C216 171 207 167 202 163 C198 151 187 145 175 147 Z"/>
      </clipPath>
      <clipPath id="${prefix}-lid-right">
        <path d="M269 135 C264 126 265 104 274 87 C282 72 298 65 312 69 C332 71 344 94 345 116 L344 130 C332 128 324 134 319 138 C310 133 299 137 285 145 L278 151 C274 147 271 141 269 135 Z"/>
      </clipPath>
      <clipPath id="${prefix}-iris-cut">
        <ellipse cx="228.1" cy="123.1" rx="20.3" ry="27"/>
        <ellipse cx="290.9" cy="119.4" rx="17.5" ry="25.5"/>
      </clipPath>
    </defs>
    <g data-part="actor">
      <g data-part="left-leg"><use href="#${prefix}-sprite-closed" clip-path="url(#${prefix}-left-leg)"/></g>
      <g data-part="right-leg"><use href="#${prefix}-sprite-closed" clip-path="url(#${prefix}-right-leg)"/></g>
      <g data-part="moving-arm">
        <path data-part="upper-outline" fill="none" stroke="#171511" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
        <path data-part="upper-color" fill="none" stroke="#f9df48" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>
        <g data-part="hand" stroke="#21180d" stroke-linejoin="round" stroke-linecap="round">
          <path data-part="hand-outline" fill="#f9df48" stroke-width="4"/>
          <path data-part="hand-crease" fill="none" stroke-width="2.8"/>
        </g>
      </g>
      <g stroke="#171511" stroke-width="4.2" stroke-linejoin="round">
        <path d="M119 298 L157 306 L158 350 L119 342 Z" fill="#86491f"/>
        <path d="M111 278 L155 282 L157 309 L118 302 Z" fill="#d6e8f6"/>
        <path d="M106 267 Q107 278 114 280 Q127 277 139 282 L145 267 Z" fill="#a3a62a" stroke="#766c16"/>
      </g>
      <g mask="url(#${prefix}-body-cut)"><use href="#${prefix}-sprite-closed"/><use data-part="mouth" href="#${prefix}-sprite-open" clip-path="url(#${prefix}-mouth-cut)" opacity="0"/></g>
      <g data-part="eye-look" opacity="0">
        <ellipse cx="228.1" cy="123.1" rx="20.8" ry="27.7" fill="#fafbf7"/>
        <ellipse cx="290.9" cy="119.4" rx="18.1" ry="26.2" fill="#fafbf7"/>
        <g data-part="irises"><use href="#${prefix}-sprite-closed" clip-path="url(#${prefix}-iris-cut)"/></g>
      </g>
      <g data-part="eyebrows" opacity="0" fill="none" stroke="#594222" stroke-width="5" stroke-linecap="round">
        <path d="M192 56 Q210 42 232 51 M281 49 Q297 36 317 43"/>
      </g>
      <g data-part="lids" fill="#f9dc42" stroke="#3f2a13" stroke-width="3.8">
        <g clip-path="url(#${prefix}-lid-left)"><path data-part="blink-left" d="M165 -60 H271 V78 Q221 94 165 79 Z"/></g>
        <g clip-path="url(#${prefix}-lid-right)"><path data-part="blink-right" d="M260 -60 H354 V70 Q312 87 260 74 Z"/></g>
        <g fill="none" stroke-linecap="round">
          <path data-part="crease-left" d="M190 131 Q220 156 249 129" opacity="0"/>
          <path data-part="crease-right" d="M279 123 Q305 143 332 121" opacity="0"/>
        </g>
      </g>
      <g stroke="#171511" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <path data-part="left-outline" stroke-width="22"/>
        <path data-part="left-color" stroke="#f9df48" stroke-width="15"/>
        <g data-part="left-hand" stroke="#21180d">
          <path data-part="left-hand-outline" fill="#f9df48" stroke-width="4"/>
          <path data-part="left-hand-crease" stroke-width="2.8"/>
        </g>
        <path d="M74 234 C77 219 96 213 111 212 C126 211 134 217 130 230
          C126 244 111 253 100 257 C94 260 89 258 85 252
          Q89 244 81 232 Z" fill="#f4f8fa" stroke-width="4.2"/>
      </g>
    </g>
        </g>
      </svg>`;

    const part = (name) => container.querySelector(`[data-part="${name}"]`);
    const frame = part("frame");
    const actor = part("actor");
    const armOutline = part("upper-outline");
    const armColor = part("upper-color");
    const hand = part("hand");
    const handOutline = part("hand-outline");
    const handCrease = part("hand-crease");
    const leftOutline = part("left-outline");
    const leftColor = part("left-color");
    const leftHand = part("left-hand");
    const leftHandOutline = part("left-hand-outline");
    const leftHandCrease = part("left-hand-crease");
    const leftLeg = part("left-leg");
    const rightLeg = part("right-leg");
    const eyeLook = part("eye-look");
    const irises = part("irises");
    const eyebrows = part("eyebrows");
    const lids = [part("blink-left"), part("blink-right")];
    const eyelids = [part("crease-left"), part("crease-right")];
    const pointer = part("pointer");
    const rodLines = [part("rod-outline"), part("rod-color")];
    const rodTip = part("rod-tip");
    const mouth = part("mouth");
    const pose = {
      stageX: x, stageY: y, stageSize: size, shift, angle: -.8, squash: 1, gaze: 0, blink: 0, brow: 0,
      elbowX: 430, elbowY: 265, wristX: 450, wristY: 285, wristAngle: 151, face: .93,
      ...leftRest,
      lift: 0, leftFoot: 0, rightFoot: 0, leftKnee: 1, rightKnee: 1,
      targetX: 0, targetY: 0, point: 0,
    };
    const relaxedArm = {
      elbowX: 430, elbowY: 265, wristX: 450, wristY: 285, wristAngle: 151, face: .93,
    };

    function curvedArm(shoulderX, shoulderY, elbowX, elbowY, wristX, wristY) {
      return `M ${shoulderX} ${shoulderY} L ${mix(elbowX, shoulderX, .24)} ${mix(elbowY, shoulderY, .24)}
        Q ${elbowX} ${elbowY} ${mix(elbowX, wristX, .20)} ${mix(elbowY, wristY, .20)}
        L ${wristX} ${wristY}`;
    }

    function draw() {
      const { stageX, stageY, stageSize, shift, angle, squash, gaze, blink, brow, elbowX, elbowY,
        wristX, wristY, wristAngle, face, targetX, targetY, point,
        leftElbowX, leftElbowY, leftWristX, leftWristY, leftWristAngle, leftFace,
        lift, leftFoot, rightFoot, leftKnee, rightKnee } = pose;
      const scale = stageSize / 500;
      const wide = 1 + (1 - squash) * .38;
      frame.setAttribute("transform", `translate(${stageX + shift} ${stageY}) scale(${scale})`);
      actor.setAttribute("transform", `translate(244 ${482 + lift}) rotate(${angle}) scale(${wide} ${squash}) translate(-244 -482)`);
      const arm = curvedArm(403, 243, elbowX, elbowY, wristX, wristY);
      armOutline.setAttribute("d", arm);
      armColor.setAttribute("d", arm);
      hand.setAttribute("transform", `translate(${wristX} ${wristY}) rotate(${wristAngle}) scale(${face} 1)`);
      const left = curvedArm(82, 243, leftElbowX, leftElbowY, leftWristX, leftWristY);
      leftOutline.setAttribute("d", left);
      leftColor.setAttribute("d", left);
      leftHand.setAttribute("transform", `translate(${leftWristX} ${leftWristY}) rotate(${leftWristAngle}) scale(${-leftFace} 1)`);
      leftLeg.setAttribute("transform", `translate(187 369) rotate(${leftFoot}) scale(1 ${leftKnee}) translate(-187 -369)`);
      rightLeg.setAttribute("transform", `translate(299 362) rotate(${rightFoot}) scale(1 ${rightKnee}) translate(-299 -362)`);
      irises.setAttribute("transform", `translate(${gaze * 10} ${-Math.abs(gaze) * 8})`);
      eyeLook.setAttribute("opacity", Math.min(1, Math.abs(gaze) * 10));
      eyebrows.setAttribute("transform", `translate(0 ${5 - brow * 9})`);
      eyebrows.setAttribute("opacity", brow);
      lids[0].setAttribute("transform", `translate(0 ${-19 + blink * 101})`);
      lids[1].setAttribute("transform", `translate(0 ${-19 + blink * 96})`);
      for (const lid of eyelids) lid.setAttribute("opacity", Math.max(0, (blink - .81) / .19));

      pointer.setAttribute("opacity", Math.min(1, point * 10));
      if (!point) return;
      const matrix = new DOMMatrix().translate(stageX + shift, stageY).scale(scale)
        .translate(244, 482 + lift).rotate(angle).scale(wide, squash).translate(-244, -482)
        .translate(wristX, wristY).rotate(wristAngle).scale(face, 1);
      const grip = new DOMPoint(0, -33).matrixTransform(matrix);
      const tipX = mix(grip.x, targetX, point);
      const tipY = mix(grip.y, targetY, point);
      for (const line of rodLines) {
        line.setAttribute("x1", grip.x);
        line.setAttribute("y1", grip.y);
        line.setAttribute("x2", tipX);
        line.setAttribute("y2", tipY);
      }
      rodTip.setAttribute("cx", tipX);
      rodTip.setAttribute("cy", tipY);
    }
    function to(at, duration, values, ease = "sine.inOut") {
      timeline.to(pose, { ...values, duration, ease, onUpdate: draw }, at);
    }
    function palm(at, duration, shape, side = "right") {
      timeline.to(side === "left" ? leftHandOutline : handOutline,
        { attr: { d: shape.outline }, duration, ease: "sine.inOut" }, at);
      timeline.to(side === "left" ? leftHandCrease : handCrease,
        { attr: { d: shape.crease }, duration, ease: "sine.inOut" }, at);
    }

    handOutline.setAttribute("d", palms.relaxed.outline);
    handCrease.setAttribute("d", palms.relaxed.crease);
    leftHandOutline.setAttribute("d", palms.relaxed.outline);
    leftHandCrease.setAttribute("d", palms.relaxed.crease);
    draw();

    return {
      place(at, duration, { x, y, size }, ease = "power2.inOut") {
        to(at, duration, { stageX: x, stageY: y, stageSize: size }, ease);
      },
      move(at, nextShift) { to(at, .56, { shift: nextShift }, "power2.inOut"); },
      look(at, targetX) {
        const direction = targetX - (x + pose.shift + size * .47) < -25 ? -.55 : 1;
        to(at, .07, { blink: 1 }, "power2.in");
        to(at + .10, .11, { blink: 0 }, "power2.out");
        to(at + .10, .32, { gaze: direction, angle: direction * 4.8, brow: .72 }, "power2.out");
        to(at + .48, .24, { brow: 0 });
      },
      point({ at, x: targetX, y: targetY, lead, releaseAt, end, follow = false, continuePointing = false }) {
        const start = at - lead;
        if (follow) {
          to(start, lead, { targetX, targetY, point: 1 }, "power2.inOut");
        } else {
          timeline.set(pose, { targetX, targetY, onComplete: draw }, start);
          to(start, lead * .66, { elbowX: 446, elbowY: 246 }, "power2.out");
          to(start + lead * .13, lead * .87, { wristX: 451, wristY: 180, wristAngle: -22, face: 1 }, "power3.out");
          palm(start + lead * .10, lead * .46, palms.grip);
          to(start + lead * .29, lead * .71, { point: 1 }, "power2.out");
        }
        if (continuePointing) return;
        const release = end - releaseAt;
        if (release <= 0) return;
        to(releaseAt, release * .70, { point: 0, elbowX: relaxedArm.elbowX, elbowY: relaxedArm.elbowY });
        to(releaseAt + release * .12, release * .88, {
          wristX: relaxedArm.wristX, wristY: relaxedArm.wristY, wristAngle: relaxedArm.wristAngle, face: relaxedArm.face,
        });
        palm(releaseAt + release * .38, release * .62, palms.relaxed);
      },
      present(at, duration) {
        to(at, duration * .4, { elbowX: 454, elbowY: 249 }, "power2.out");
        to(at + duration * .10, duration * .38, { wristX: 483, wristY: 215, wristAngle: 72, face: 1 }, "power2.out");
        palm(at + duration * .22, duration * .31, palms.open);
        to(at + duration * .55, duration * .45, relaxedArm);
        palm(at + duration * .63, duration * .37, palms.relaxed);
      },
      greet(at, duration) {
        to(at, duration * .27, { leftElbowX: 46, leftElbowY: 222, angle: -4 }, "power2.out");
        to(at + duration * .08, duration * .24,
          { leftWristX: 47, leftWristY: 160, leftWristAngle: -21, leftFace: .92 }, "power2.out");
        palm(at + duration * .17, duration * .20, palms.open, "left");
        to(at + duration * .33, duration * .15,
          { leftElbowX: 42, leftWristX: 29, leftWristY: 171, leftWristAngle: -37, leftFace: .88 });
        palm(at + duration * .38, duration * .14, halfOpenPalm, "left");
        to(at + duration * .48, duration * .17,
          { leftWristX: 48, leftWristY: 158, leftWristAngle: 16, leftFace: 1, angle: 2 });
        palm(at + duration * .54, duration * .15, palms.open, "left");
        to(at + duration * .67, duration * .33, { ...leftRest, angle: -.8 });
        palm(at + duration * .72, duration * .28, palms.relaxed, "left");
      },
      think(at, duration) {
        to(at, duration * .24, { leftElbowX: 108, leftElbowY: 306, angle: 5.8 }, "power2.out");
        to(at + duration * .10, duration * .22,
          { leftWristX: 153, leftWristY: 253, leftWristAngle: 32, leftFace: .89, gaze: .85 }, "power2.out");
        palm(at + duration * .20, duration * .18, palms.grip, "left");
        to(at + duration * .42, duration * .23, { angle: 8, brow: .82 }, "sine.inOut");
        to(at + duration * .68, duration * .32, { ...leftRest, angle: -.8, gaze: 0, brow: 0 });
        palm(at + duration * .73, duration * .27, palms.relaxed, "left");
      },
      openBoth(at, duration) {
        to(at, duration * .29, { leftElbowX: 59, leftElbowY: 266, elbowX: 452, elbowY: 258,
          squash: .982 }, "power2.out");
        to(at + duration * .09, duration * .27,
          { leftWristX: 28, leftWristY: 237, leftWristAngle: -82, leftFace: .91,
            wristX: 486, wristY: 225, wristAngle: 72, face: .95, squash: 1.035, gaze: 0 }, "power2.out");
        palm(at + duration * .18, duration * .22, palms.open, "right");
        palm(at + duration * .23, duration * .23, palms.open, "left");
        to(at + duration * .49, duration * .16, { squash: 1, leftWristY: 245, wristY: 231 });
        to(at + duration * .67, duration * .33, { ...leftRest, ...relaxedArm });
        palm(at + duration * .73, duration * .27, palms.relaxed, "left");
        palm(at + duration * .76, duration * .24, palms.relaxed, "right");
      },
      hop(at, duration) {
        to(at, duration * .22, { squash: .88, leftKnee: .96, rightKnee: .97, angle: -2.2, gaze: 0, brow: 0 }, "sine.in");
        to(at + duration * .22, duration * .20, { lift: -38, squash: 1.08, leftFoot: 13,
          rightFoot: -11, leftKnee: .87, rightKnee: .93, angle: 2.8 }, "power2.out");
        to(at + duration * .22, duration * .28, { leftElbowX: 51, leftElbowY: 252,
          leftWristX: 43, leftWristY: 222, leftWristAngle: -74, elbowX: 453, elbowY: 257,
          wristX: 478, wristY: 219, wristAngle: 68 }, "power2.out");
        palm(at + duration * .28, duration * .22, palms.open, "left");
        palm(at + duration * .31, duration * .20, palms.open);
        to(at + duration * .42, duration * .23, { lift: 0, squash: .92, leftFoot: 0,
          rightFoot: 0, leftKnee: 1, rightKnee: 1, angle: -1.4 }, "power2.in");
        to(at + duration * .58, duration * .37, { ...leftRest, ...relaxedArm }, "power2.out");
        to(at + duration * .65, duration * .35, { squash: 1, angle: -.8 }, "power2.out");
        palm(at + duration * .69, duration * .31, palms.relaxed, "left");
        palm(at + duration * .71, duration * .29, palms.relaxed);
      },
      finish(at, duration, { wave = false } = {}) {
        to(at, duration * .36, { gaze: 0, angle: -.8, brow: 0 }, "power2.out");
        to(at + duration * .20, duration * .19, { squash: .94 }, "sine.in");
        to(at + duration * .39, duration * .24, { squash: 1 }, "power2.out");
        if (!wave) return;
        to(at + duration * .07, duration * .31, { elbowX: 452, elbowY: 249 }, "power2.out");
        to(at + duration * .15, duration * .26, { wristX: 462, wristY: 178, wristAngle: -23, face: .87 }, "power2.out");
        palm(at + duration * .25, duration * .17, palms.open);
        to(at + duration * .41, duration * .15, { wristX: 484, wristY: 189, wristAngle: 26, face: 1 });
        palm(at + duration * .44, duration * .14, halfOpenPalm);
        to(at + duration * .56, duration * .14, { wristX: 454, wristY: 174, wristAngle: -24, face: .82 });
        palm(at + duration * .59, duration * .13, palms.open);
        to(at + duration * .70, duration * .30, relaxedArm);
        palm(at + duration * .79, duration * .21, palms.relaxed);
      },
      mouth(at, open) { timeline.set(mouth, { opacity: open }, at); },
    };
  };
})();
