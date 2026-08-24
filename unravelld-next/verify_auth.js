const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
  const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });

  const consoleErrors = [];
  page.on('console', (msg) => {
    if (msg.type() === 'error') consoleErrors.push(msg.text());
  });
  page.on('pageerror', (err) => consoleErrors.push('pageerror: ' + err.message));

  await page.goto('http://localhost:8080/auth.html', { waitUntil: 'networkidle' });
  await page.waitForSelector('#water-ripple-overlay', { timeout: 10000 });
  await page.waitForTimeout(1500); // let video actually start decoding

  await page.screenshot({ path: 'C:/Users/saadz/AppData/Local/Temp/claude/d--unravelld-designs/43c92695-331d-477b-9be3-6dd7c05acbda/scratchpad/auth_initial.png' });

  // Simulate mouse movement to trigger ripples, like a user would
  for (let i = 0; i < 20; i++) {
    await page.mouse.move(300 + i * 20, 400 + Math.sin(i) * 100, { steps: 3 });
    await page.waitForTimeout(30);
  }
  await page.screenshot({ path: 'C:/Users/saadz/AppData/Local/Temp/claude/d--unravelld-designs/43c92695-331d-477b-9be3-6dd7c05acbda/scratchpad/auth_ripple.png' });

  // Measure rAF frame timing stability over ~3s (proxy for "stutter")
  const frameStats = await page.evaluate(() => {
    return new Promise((resolve) => {
      const deltas = [];
      let last = performance.now();
      let frames = 0;
      function tick(now) {
        deltas.push(now - last);
        last = now;
        frames++;
        if (frames < 150) {
          requestAnimationFrame(tick);
        } else {
          resolve(deltas);
        }
      }
      requestAnimationFrame(tick);
    });
  });

  const avg = frameStats.reduce((a, b) => a + b, 0) / frameStats.length;
  const max = Math.max(...frameStats);
  const min = Math.min(...frameStats);
  const variance = frameStats.reduce((a, b) => a + (b - avg) ** 2, 0) / frameStats.length;
  const stddev = Math.sqrt(variance);

  // How many videos are actually playing (not paused) right now
  const videoPlayState = await page.evaluate(() => {
    return Array.from(document.querySelectorAll('.video-bg-container video')).map((v) => ({
      id: v.id,
      paused: v.paused,
      hasSrc: !!v.getAttribute('src'),
      active: v.classList.contains('active'),
    }));
  });

  console.log('--- Frame timing (ms) over', frameStats.length, 'frames ---');
  console.log('avg:', avg.toFixed(2), 'min:', min.toFixed(2), 'max:', max.toFixed(2), 'stddev:', stddev.toFixed(2));
  console.log('--- Video play state ---');
  console.log(JSON.stringify(videoPlayState, null, 2));
  console.log('--- Console errors ---');
  console.log(consoleErrors.length ? consoleErrors.join('\n') : '(none)');

  await browser.close();
})();
