// Renders a HireData animation (assets/template.html, assets/announce-4x5.html or a copy) to MP4: 1080 px wide, 30 fps, H.264,
// plus a JPG of the last frame. The page sets its own size (window.SIZE, 720x720 or 720x900) and exposes setT(t) and SCENE.dur.
// Frame by frame, so the video is smooth whatever the machine. Needs Node 18+ and Chrome or Chromium, and a shell to run it.
// Usage: node render.js <animation.html> [scene] [out.mp4]   (OUT_W=1920 node render.js ... for a 1920 px wide 16:9 video)
//   Chrome: $CHROME, else the macOS app, else Playwright's Chromium, else google-chrome / chromium on the PATH.
//   Encoding: Chrome's own H.264 encoder (WebCodecs). Chromium builds without H.264 fall back to ffmpeg if it is installed.
const { spawn, spawnSync } = require('child_process'); const fs = require('fs'); const path = require('path'); const os = require('os');
const mux = require('./mux.js');
const [file, scene, outArg] = process.argv.slice(2);
if (!file) { console.error('Usage: node render.js <animation.html> [scene] [out.mp4]'); process.exit(1); }
const out = path.resolve(outArg || file.replace(/\.html?$/, '') + (scene ? '-' + scene : '') + '.mp4');
const FPS = 30, OUT_W = Number(process.env.OUT_W) || 1080, HOLD = 1.5; // OUT_W: video width (OUT_W=1920 for 16:9); HOLD: seconds on the last frame
const has = cmd => spawnSync(cmd, ['--version'], { stdio: 'ignore' }).status === 0;
function findChrome() {
  if (process.env.CHROME) return process.env.CHROME;
  const mac = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
  if (fs.existsSync(mac)) return mac;
  try { const p = require('playwright').chromium.executablePath(); if (fs.existsSync(p)) return p; } catch {}
  for (const c of ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser']) if (has(c)) return c;
  throw new Error('No Chrome found. Set CHROME=/path/to/chrome.');
}
const port = 9400 + Math.floor(Math.random() * 400);
const sleep = ms => new Promise(r => setTimeout(r, ms));
// Chrome keeps its sandbox. --no-sandbox is only a fallback: when HD_NO_SANDBOX=1 is set, or when Chrome does not start
// with the sandbox (typical in containers and when running as root).
let chrome;
const launch = noSandbox => { chrome = spawn(findChrome(), ['--headless=new', ...(noSandbox ? ['--no-sandbox'] : []), '--remote-debugging-port=' + port, '--user-data-dir=' + path.join(os.tmpdir(), 'hd-anim-' + port), '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' }); };
const findPage = async tries => { for (let i = 0; i < tries; i++) { try { const p = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(x => x.type === 'page'); if (p) return p; } catch {} await sleep(200); } };
(async () => {
  const forced = process.env.HD_NO_SANDBOX === '1';
  launch(forced);
  let t = await findPage(forced ? 50 : 25);
  if (!t && !forced) { chrome.kill(); await sleep(300); console.error('Chrome did not start with its sandbox; retrying with --no-sandbox (container fallback).'); launch(true); t = await findPage(50); }
  if (!t) throw new Error('Chrome did not start. Set CHROME=/path/to/chrome, or HD_NO_SANDBOX=1 inside a container.');
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const pend = {}; ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; } };
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async expr => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails).slice(0, 400)); return r.result.result.value; };
  await send('Page.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 720, height: 900, deviceScaleFactor: OUT_W / 720, mobile: false });
  const url = 'file://' + path.resolve(file) + '?render=1' + (scene ? '&s=' + encodeURIComponent(scene) : '');
  await send('Page.navigate', { url });
  let ready = false;
  for (let i = 0; i < 600 && !(ready = await ev('window.READY===true').catch(() => false)); i++) await sleep(100);
  if (!ready) throw new Error('The animation did not load within 60 s. Fonts: run scripts/fetch-fonts.js <folder of the html> when Google Fonts is blocked.');
  const [w, h] = await ev('window.SIZE || [720, 720]');
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: OUT_W / w, mobile: false });
  const W = OUT_W, Hh = Math.round(OUT_W * h / w);
  const dur = await ev('SCENE.dur'), N = Math.ceil((dur + HOLD) * FPS);
  const cfg = `{codec:'avc1.640033',width:${W},height:${Hh},bitrate:1600000,framerate:${FPS},avc:{format:'avc'}}`;
  const webcodecs = await ev(`(async()=>{try{return typeof VideoEncoder!=='undefined'&&(await VideoEncoder.isConfigSupported(${cfg})).supported}catch(e){return false}})()`);
  const frame = async i => { await ev(`setT(${Math.min(i / FPS, dur)});1`); return (await send('Page.captureScreenshot', { format: 'png' })).result.data; };
  if (webcodecs) {
    await ev(`window.OUT=[];window.DESC=null;window.ENC=new VideoEncoder({output:(c,m)=>{if(m&&m.decoderConfig&&m.decoderConfig.description&&!DESC)DESC=new Uint8Array(m.decoderConfig.description);const b=new Uint8Array(c.byteLength);c.copyTo(b);OUT.push([b,c.type==='key'])},error:e=>console.log(e.message)});ENC.configure(${cfg});
      window.b64=b=>{let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode.apply(null,b.subarray(i,i+32768));return btoa(s)};
      window.enc=async(d,i)=>{const bm=await createImageBitmap(await (await fetch('data:image/png;base64,'+d)).blob());const vf=new VideoFrame(bm,{timestamp:Math.round(i*1e6/${FPS}),duration:Math.round(1e6/${FPS})});ENC.encode(vf,{keyFrame:i%60===0});vf.close();bm.close();while(ENC.encodeQueueSize>4)await new Promise(r=>setTimeout(r,5));return 1};1`);
    const samples = [];
    const drain = async () => { for (const [d, k] of await ev(`OUT.splice(0).map(([b,k])=>[b64(b),k])`)) samples.push({ data: Buffer.from(d, 'base64'), key: k }); };
    for (let i = 0; i < N; i++) { await ev(`enc('${await frame(i)}',${i})`); if (i % 30 === 29) await drain(); }
    await ev('ENC.flush().then(()=>1)'); await drain();
    const avcC = Buffer.from(await ev('b64(DESC)'), 'base64');
    fs.writeFileSync(out, mux({ w: W, h: Hh, fps: FPS, avcC, samples }));
  } else {
    if (!has('ffmpeg')) throw new Error('This Chrome cannot encode H.264 and ffmpeg is not installed. Install ffmpeg or set CHROME to Google Chrome.');
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'hd-frames-'));
    for (let i = 0; i < N; i++) fs.writeFileSync(path.join(dir, `f_${String(i).padStart(5, '0')}.png`), Buffer.from(await frame(i), 'base64'));
    const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, 'f_%05d.png'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'veryfast', out], { stdio: 'inherit' });
    fs.rmSync(dir, { recursive: true, force: true });
    if (r.status !== 0) throw new Error('ffmpeg failed');
  }
  const jpg = (await send('Page.captureScreenshot', { format: 'jpeg', quality: 85 })).result.data;
  fs.writeFileSync(out.replace(/\.mp4$/, '.jpg'), Buffer.from(jpg, 'base64'));
  console.log('saved', out, `${W}x${Hh},`, N, 'frames,', Math.round(fs.statSync(out).size / 1024) + ' KB');
  ws.close(); chrome.kill(); process.exit(0);
})().catch(e => { console.error(e.message || e); chrome.kill(); process.exit(1); });
