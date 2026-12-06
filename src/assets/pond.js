/* Nurila Ongarova — "pond" background animation.
   Small koi swim behind the content with a natural body wave; drops fall and spread rings on the water;
   a click or tap makes a ring and the fish swim towards it for a moment.
   Progressive enhancement: nothing runs if the visitor prefers reduced motion, if canvas is missing,
   or if this file fails to load. Pauses when the tab is hidden. */
(function () {
  "use strict";
  if (!window.matchMedia || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  var canvas = document.createElement("canvas");
  if (!canvas.getContext) return;
  canvas.className = "pond";
  canvas.setAttribute("aria-hidden", "true");
  document.body.insertBefore(canvas, document.body.firstChild);
  var ctx = canvas.getContext("2d");
  var W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);

  function resize() {
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    canvas.style.width = W + "px"; canvas.style.height = H + "px";
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  resize();
  window.addEventListener("resize", resize);

  function light() { return document.documentElement.getAttribute("data-theme") === "light"; }
  function rand(a, b) { return a + Math.random() * (b - a); }

  // ---- Koi ----
  var fishCount = W < 700 ? 3 : 5;
  var fish = [];
  for (var i = 0; i < fishCount; i++) {
    fish.push({
      x: rand(0, W), y: rand(0, H), a: rand(0, Math.PI * 2),
      speed: rand(0.45, 0.85), len: rand(80, 120), phase: rand(0, 10),
      seed: rand(0, 1000), pale: i % 2 === 0, target: null, until: 0
    });
  }

  function steer(f, t, now) {
    var turn = Math.sin(now / 2400 + f.seed) * 0.006 + Math.sin(now / 900 + f.seed * 2) * 0.004;
    if (f.target && now < f.until) {
      var want = Math.atan2(f.target.y - f.y, f.target.x - f.x);
      var d = Math.atan2(Math.sin(want - f.a), Math.cos(want - f.a));
      turn += d * 0.04;
    } else {
      f.target = null;
    }
    f.a += turn;
    var boost = f.target ? 1.8 : 1;
    f.x += Math.cos(f.a) * f.speed * boost;
    f.y += Math.sin(f.a) * f.speed * boost;
    f.phase += 0.08 * f.speed * boost + 0.02;
    var m = f.len + 20;
    if (f.x < -m) f.x = W + m; if (f.x > W + m) f.x = -m;
    if (f.y < -m) f.y = H + m; if (f.y > H + m) f.y = -m;
  }

  function drawFish(f) {
    var n = 14, left = [], right = [], spine = [];
    var ca = Math.cos(f.a), sa = Math.sin(f.a);
    for (var k = 0; k <= n; k++) {
      var s = k / n;
      var wave = Math.sin(f.phase - s * 4.2) * f.len * 0.09 * (s * s + 0.15);
      var bx = f.x - ca * s * f.len - sa * wave;
      var by = f.y - sa * s * f.len + ca * wave;
      spine.push([bx, by]);
      // koi profile: rounded head, widest at ~30 %, slim tail stem
      var prof = s < 0.3 ? 0.62 + Math.sqrt(s / 0.3) * 0.38 : 1 - Math.pow((s - 0.3) / 0.7, 0.9) * 0.88;
      var w = f.len * 0.16 * prof;
      left.push([bx - sa * w, by + ca * w]);
      right.push([bx + sa * w, by - ca * w]);
    }
    var isLight = light();
    var body = f.pale ? (isLight ? "rgba(120,140,170,.42)" : "rgba(236,230,218,.42)")
                      : (isLight ? "rgba(30,50,80,.34)" : "rgba(130,160,200,.34)");
    var fin = f.pale ? (isLight ? "rgba(120,140,170,.26)" : "rgba(236,230,218,.24)")
                     : (isLight ? "rgba(30,50,80,.22)" : "rgba(130,160,200,.2)");
    // tail: two flowing lobes
    var tail = spine[n], pre = spine[n - 2];
    var ta = Math.atan2(tail[1] - pre[1], tail[0] - pre[0]);
    var flick = Math.sin(f.phase - 4.6) * 0.5;
    ctx.fillStyle = fin;
    for (var side = -1; side <= 1; side += 2) {
      var ang = ta + side * 0.55 + flick;
      ctx.beginPath();
      ctx.moveTo(tail[0], tail[1]);
      ctx.quadraticCurveTo(
        tail[0] + Math.cos(ta + side * 0.9) * f.len * 0.3, tail[1] + Math.sin(ta + side * 0.9) * f.len * 0.3,
        tail[0] + Math.cos(ang) * f.len * 0.55, tail[1] + Math.sin(ang) * f.len * 0.55);
      ctx.quadraticCurveTo(
        tail[0] + Math.cos(ta) * f.len * 0.12, tail[1] + Math.sin(ta) * f.len * 0.12,
        tail[0], tail[1]);
      ctx.fill();
    }
    // pectoral fins
    var p = spine[3], pf = Math.sin(f.phase * 0.7) * 0.4;
    for (var sd = -1; sd <= 1; sd += 2) {
      var fa = f.a + Math.PI + sd * (2.1 + pf);
      ctx.beginPath();
      ctx.moveTo(p[0], p[1]);
      ctx.quadraticCurveTo(p[0] + Math.cos(fa) * f.len * 0.12, p[1] + Math.sin(fa) * f.len * 0.12,
                           p[0] + Math.cos(fa + sd * 0.4) * f.len * 0.24, p[1] + Math.sin(fa + sd * 0.4) * f.len * 0.24);
      ctx.lineTo(spine[4][0], spine[4][1]);
      ctx.fill();
    }
    // body
    ctx.fillStyle = body;
    var head = [f.x + ca * f.len * 0.06, f.y + sa * f.len * 0.06];
    ctx.beginPath();
    ctx.moveTo(left[0][0], left[0][1]);
    for (var j = 1; j <= n; j++) ctx.lineTo(left[j][0], left[j][1]);
    for (var r = n; r >= 0; r--) ctx.lineTo(right[r][0], right[r][1]);
    ctx.quadraticCurveTo(head[0] + ca * f.len * 0.04, head[1] + sa * f.len * 0.04, left[0][0], left[0][1]);
    ctx.closePath();
    ctx.fill();
    // dorsal stripe for a koi look
    ctx.strokeStyle = fin; ctx.lineWidth = f.len * 0.025;
    ctx.beginPath(); ctx.moveTo(spine[2][0], spine[2][1]);
    for (var q = 3; q <= 9; q++) ctx.lineTo(spine[q][0], spine[q][1]);
    ctx.stroke();
  }

  // ---- Drops and rings ----
  var rings = [], drops = [];
  function drop(x, y, big) {
    rings.push({ x: x, y: y, r: 2, max: big ? 140 : rand(50, 110), life: 1, speed: big ? 1.6 : rand(0.7, 1.1), strong: false });
  }
  // A splash: several waves one after another, plus droplets thrown outwards.
  function splash(x, y) {
    for (var k = 0; k < 5; k++) {
      rings.push({ x: x, y: y, r: 2 - k * 22, max: rand(220, 320) - k * 20, life: 1, speed: 2.4 - k * 0.2, strong: true });
    }
    for (var d = 0; d < 16; d++) {
      var a = rand(0, Math.PI * 2), v = rand(1.5, 4.5);
      drops.push({ x: x, y: y, vx: Math.cos(a) * v, vy: Math.sin(a) * v - rand(1, 3), life: 1, size: rand(1.5, 3.5) });
    }
  }
  var nextDrop = 0, lastTrail = { x: -999, y: -999, t: 0 };

  document.addEventListener("pointerdown", function (e) {
    splash(e.clientX, e.clientY);
    var now = performance.now();
    fish.forEach(function (f) { f.target = { x: e.clientX, y: e.clientY }; f.until = now + rand(2500, 4000); });
  }, { passive: true });

  // Moving the mouse or sliding a finger leaves a trail of small ripples.
  document.addEventListener("pointermove", function (e) {
    var now = performance.now();
    var dx = e.clientX - lastTrail.x, dy = e.clientY - lastTrail.y;
    if (now - lastTrail.t > 70 && dx * dx + dy * dy > 900) {
      rings.push({ x: e.clientX, y: e.clientY, r: 1, max: rand(40, 70), life: 1, speed: 1.1, strong: false });
      lastTrail = { x: e.clientX, y: e.clientY, t: now };
    }
  }, { passive: true });

  function drawRings() {
    var isLight = light();
    for (var i = rings.length - 1; i >= 0; i--) {
      var g = rings[i];
      g.r += g.speed;
      g.life = g.r <= 0 ? 1 : 1 - g.r / g.max;
      if (g.life <= 0) { rings.splice(i, 1); continue; }
      if (g.r <= 0) continue;
      var base = g.strong ? 0.6 : 0.35;
      for (var k = 0; k < 3; k++) {
        var rr = g.r - k * 9;
        if (rr <= 0) continue;
        ctx.strokeStyle = (isLight ? "rgba(31,93,150," : "rgba(156,195,230,") + (g.life * (base - k * 0.1)).toFixed(3) + ")";
        ctx.lineWidth = (g.strong ? 2 : 1.2) - k * 0.3;
        ctx.beginPath();
        ctx.ellipse(g.x, g.y, rr, rr * 0.92, 0, 0, Math.PI * 2);
        ctx.stroke();
      }
    }
  }

  var running = true;
  document.addEventListener("visibilitychange", function () {
    running = !document.hidden;
    if (running) requestAnimationFrame(frame);
  });

  function frame(now) {
    if (!running) return;
    ctx.clearRect(0, 0, W, H);
    if (now > nextDrop) { drop(rand(0, W), rand(0, H), false); nextDrop = now + rand(700, 1600); }
    drawRings();
    var col = light() ? "rgba(31,93,150," : "rgba(200,225,245,";
    for (var d = drops.length - 1; d >= 0; d--) {
      var p = drops[d];
      p.x += p.vx; p.y += p.vy; p.vy += 0.12; p.life -= 0.025;
      if (p.life <= 0) { if (Math.random() < 0.4) drop(p.x, p.y, false); drops.splice(d, 1); continue; }
      ctx.fillStyle = col + (p.life * 0.8).toFixed(3) + ")";
      ctx.beginPath(); ctx.arc(p.x, p.y, p.size * p.life + 0.5, 0, Math.PI * 2); ctx.fill();
    }
    for (var i = 0; i < fish.length; i++) { steer(fish[i], null, now); drawFish(fish[i]); }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
