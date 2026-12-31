CONSOLE_HTML = """<!doctype html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Compastian AI Analytics — API Console &amp; Security Gateway</title>
  <meta name="description" content="Built-in Web Console, Swagger Docs, IP Allowlist, dan API Key Manager untuk Compastian AI Analytics Service (FastAPI)." />
  <meta name="geo.region" content="ID-JI" />
  <meta name="geo.placename" content="Surabaya" />
  <meta name="theme-color" content="#07090D" />
  <link rel="icon" href="/brand/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="512x512" href="/brand/favicon-512.png" />
  <link rel="apple-touch-icon" sizes="180x180" href="/brand/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="Compastian AI Analytics — API Console &amp; Security Gateway" />
  <meta property="og:description" content="Swagger Docs, IP Allowlist, API Key Manager &amp; AI Analytics Console untuk ekosistem Compastian Group." />
  <meta property="og:image" content="/brand/og-image.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="/brand/og-image.jpg" />
  <style>
    :root { --bg:#07090d; --ink:#f3f4f6; --muted:#9ca3af; --pri:#ff6a1a; --sec:#ffb020; --ok:#10b981; --warn:#f59e0b; --err:#fb7185; }
    * { box-sizing:border-box; }
    html,body { margin:0; min-height:100vh; font-family:'Segoe UI',system-ui,sans-serif; background:#07090d;
      background-image:radial-gradient(900px 550px at 88% -8%,rgba(255,106,26,.15),transparent 62%),radial-gradient(700px 500px at 8% 40%,rgba(148,163,184,.08),transparent 65%);
      color:var(--ink); overflow-x:clip; }
    .shell { max-width:1220px; margin:0 auto; padding:18px 16px 56px; }
    .glass { background:linear-gradient(155deg,rgba(255,255,255,.065),rgba(255,255,255,.018)); backdrop-filter:blur(22px);
      border:1px solid rgba(255,255,255,.12); border-radius:20px; box-shadow:0 24px 52px -24px rgba(0,0,0,.78); }
    .status-bar { display:flex; flex-wrap:wrap; justify-content:flex-end; gap:8px; margin-bottom:10px; }
    .pill { display:inline-flex; align-items:center; gap:6px; padding:4px 10px; border-radius:999px; font-size:11px; font-weight:600;
      font-family:ui-monospace,Consolas,monospace; background:rgba(255,255,255,.05); border:1px solid rgba(255,255,255,.14); color:#cbd5e1; white-space:nowrap; }
    .dot { width:7px; height:7px; border-radius:50%; background:var(--ok); }
    .dot.warn { background:var(--warn); }
    .topbar { display:flex; align-items:center; justify-content:space-between; gap:12px; padding:12px 20px; border-radius:999px; margin-bottom:24px; flex-wrap:wrap; }
    .brand { display:flex; align-items:center; gap:10px; text-decoration:none; color:#fff; font-weight:800; letter-spacing:.05em; font-size:14.5px; flex-shrink:0; white-space:nowrap; }
    .brand img { height:32px; width:auto; display:block; }
    nav { display:flex; align-items:center; gap:12px; flex-wrap:nowrap; }
    nav a { color:#cbd5e1; text-decoration:none; font-size:13px; font-weight:500; white-space:nowrap; }
    nav a:hover { color:var(--pri); }
    .burger { display:none; align-items:center; justify-content:center; width:38px; height:38px; border-radius:999px;
      background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.16); color:#fff; cursor:pointer; font-size:17px; flex-shrink:0; }
    .topbar.open nav { display:flex; flex-direction:column; align-items:stretch; width:100%; padding-top:12px; margin-top:8px; border-top:1px solid rgba(255,255,255,.1); }
    .btn { background:linear-gradient(180deg,#ff7a2f,#e8590c); color:#fff; border:1px solid rgba(255,196,130,.4);
      border-radius:999px; padding:7px 14px; font-size:12.5px; font-weight:600; text-decoration:none; cursor:pointer; white-space:nowrap; }
    .btn-ghost { background:rgba(255,255,255,.06); color:#f8fafc; border:1px solid rgba(255,255,255,.16);
      border-radius:10px; padding:6px 11px; font-size:12px; font-weight:600; cursor:pointer; }
    .btn-del { background:rgba(244,63,94,.12); color:#fda4af; border:1px solid rgba(244,63,94,.3);
      border-radius:8px; padding:4px 9px; font-size:11px; cursor:pointer; }
    h1 { font-size:clamp(1.6rem,3.4vw,2.3rem); margin:6px 0 8px; letter-spacing:-.02em; }
    h2 { font-size:16.5px; margin:0 0 10px; }
    .muted { color:var(--muted); font-size:13.5px; }
    .mono { font-family:ui-monospace,Consolas,monospace; }
    .kpi-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; margin:20px 0; }
    .card { padding:20px; min-width:0; }
    .kpi-val { font-size:26px; font-weight:800; margin-top:6px; color:#fff; }
    .grid-2 { display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-bottom:16px; }
    .row { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:12px; }
    input,select { background:#0b0e15; border:1px solid rgba(255,255,255,.15); color:#fff; border-radius:10px; padding:8px 11px; font-size:12.5px; outline:none; }
    input:focus,select:focus { border-color:rgba(255,106,26,.7); }
    .table-scroll { overflow:auto; max-height:300px; border:1px solid rgba(255,255,255,.08); border-radius:12px; background:rgba(7,9,13,.45); }
    table { width:100%; border-collapse:collapse; font-size:12.5px; }
    th,td { text-align:left; padding:10px 12px; border-bottom:1px solid rgba(255,255,255,.07); }
    th { position:sticky; top:0; background:#0d111a; color:var(--sec); font-family:ui-monospace,Consolas,monospace; font-size:10.5px; text-transform:uppercase; letter-spacing:.07em; }
    .method { padding:2px 7px; border-radius:6px; font-size:10.5px; font-weight:700; font-family:ui-monospace,Consolas,monospace; }
    .get { background:rgba(16,185,129,.15); color:#6ee7b7; }
    .post { background:rgba(255,106,26,.2); color:#fdba74; }
    .del { background:rgba(244,63,94,.18); color:#fda4af; }
    .notice { margin:10px 0; padding:9px 12px; border-radius:10px; border:1px solid rgba(255,176,32,.35); background:rgba(255,106,26,.1); color:#fde68a; font-size:12px; display:none; }
    @media (max-width:920px){ .kpi-grid{grid-template-columns:repeat(2,minmax(0,1fr));} .grid-2{grid-template-columns:1fr;} nav{display:none;} .burger{display:inline-flex;} }
    @media (max-width:540px){ .kpi-grid{grid-template-columns:1fr;} .topbar{border-radius:18px;} }
    * { scrollbar-width:thin; scrollbar-color:rgba(255,106,26,.55) #07090d; }
  </style>
</head>
<body>
  <div class="shell">
    <div class="status-bar">
      <span class="pill"><span class="dot" id="d-ready"></span><span id="s-ready">checking...</span></span>
      <span class="pill"><span class="dot warn" id="d-cat"></span><span id="s-cat">catalog: ...</span></span>
      <span class="pill" id="s-team">Team Auth: Optional (Demo)</span>
    </div>

    <header class="glass topbar">
      <a class="brand" href="/">
        <img src="/brand/logo-cg-dark-bg.png" alt="Compastian Group" />
        <span>COMPASTIAN <span style="font-weight:400;color:#9ca3af">AI ANALYTICS</span></span>
      </a>
      <button type="button" class="burger" aria-label="Buka menu" aria-expanded="false" onclick="const h=this.closest('.topbar');const o=h.classList.toggle('open');this.setAttribute('aria-expanded',o);this.textContent=o?'✕':'☰';">☰</button>
      <nav>
        <a href="/">Console</a>
        <a href="/docs">Swagger UI ↗</a>
        <a href="/redoc">ReDoc ↗</a>
        <a href="/openapi.json">OpenAPI JSON ↗</a>
        <a href="http://localhost:5173/" target="_blank" rel="noreferrer">Command ↗</a>
        <a class="btn" href="/docs">Coba API</a>
      </nav>
    </header>

    <section style="padding:4px 4px 2px">
      <div class="mono" style="font-size:11px;color:#ff6a1a;letter-spacing:.14em;text-transform:uppercase">FastAPI • ClickHouse • Redis • Security Gateway</div>
      <h1>AI Analytics API Console &amp; Security</h1>
      <p class="muted" style="max-width:740px;margin:0">Kelola dokumentasi API (Swagger/ReDoc), <strong>IP Allowlist</strong>, <strong>API Keys</strong>, dan pantau kesehatan mesin rekomendasi AI Compastian Group langsung dari satu antarmuka.</p>
    </section>

    <div class="kpi-grid">
      <div class="glass card"><div class="mono muted" style="font-size:11px">STORAGE MODE</div><div class="kpi-val" id="k-storage">-</div></div>
      <div class="glass card"><div class="mono muted" style="font-size:11px">TOTAL PRODUK LIVE</div><div class="kpi-val" id="k-prod">-</div></div>
      <div class="glass card"><div class="mono muted" style="font-size:11px">IP ALLOWLIST</div><div class="kpi-val" id="k-ip">-</div></div>
      <div class="glass card"><div class="mono muted" style="font-size:11px">ACTIVE API KEYS</div><div class="kpi-val" id="k-keys">-</div></div>
    </div>

    <div id="notice" class="notice"></div>

    <div class="grid-2">
      <!-- IP Allowlist Manager -->
      <section class="glass card">
        <h2>Allowed IP / CIDR Rules</h2>
        <p class="muted" style="margin:0 0 10px">Batasi akses endpoint sensitif hanya untuk IP/subnet yang terdaftar.</p>
        <form id="ip-form" class="row">
          <input id="ip-val" placeholder="cth: 192.168.1.0/24 atau 10.0.0.5" style="flex:1;min-width:160px" required />
          <input id="ip-label" placeholder="Label (opsional)" style="width:130px" />
          <button type="submit" class="btn">+ Allow IP</button>
        </form>
        <div class="table-scroll">
          <table>
            <thead><tr><th>IP / CIDR</th><th>Label</th><th>Aksi</th></tr></thead>
            <tbody id="ip-body"></tbody>
          </table>
        </div>
      </section>

      <!-- API Key Manager -->
      <section class="glass card">
        <h2>API Key Generator &amp; Scopes</h2>
        <p class="muted" style="margin:0 0 10px">Buat API Key baru untuk integrasi service (Marketfront, WordPress, Bot).</p>
        <form id="key-form" class="row">
          <input id="key-name" placeholder="Nama integrasi (cth: WP Sync)" style="flex:1;min-width:140px" required />
          <select id="key-scope">
            <option value="read:analytics">read:analytics</option>
            <option value="write:track">write:track</option>
            <option value="admin:security">admin:security</option>
          </select>
          <button type="submit" class="btn">+ Create Key</button>
        </form>
        <div class="table-scroll">
          <table>
            <thead><tr><th>Nama</th><th>Key (Masked)</th><th>Scope</th><th>Aksi</th></tr></thead>
            <tbody id="key-body"></tbody>
          </table>
        </div>
      </section>
    </div>

    <!-- Endpoint Documentation Table -->
    <section class="glass card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:10px">
        <div>
          <h2 style="margin:0">Daftar Endpoint API (Terintegrasi Swagger)</h2>
          <div class="muted">Klik <strong>Swagger UI</strong> untuk mencoba request &amp; response langsung.</div>
        </div>
        <div class="row" style="margin:0">
          <a class="btn-ghost" href="/docs" style="text-decoration:none">Buka Swagger /docs</a>
          <a class="btn-ghost" href="/redoc" style="text-decoration:none">Buka ReDoc</a>
        </div>
      </div>
      <div class="table-scroll">
        <table>
          <thead><tr><th>Method</th><th>Endpoint</th><th>Deskripsi</th><th>Akses</th></tr></thead>
          <tbody>
            <tr><td><span class="method get">GET</span></td><td class="mono">/health/ready</td><td>Status layanan, ClickHouse &amp; koneksi katalog NestJS</td><td>Public</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/analytics/overview</td><td>Ringkasan KPI GMV, konversi, dan jumlah produk</td><td>Public / Key</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/analytics/sales-trend</td><td>Tren penjualan historis &amp; proyeksi AI</td><td>Public / Key</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/analytics/recommendations</td><td>Top rekomendasi produk berbasis ranking AI</td><td>Public / Key</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/analytics/anomalies</td><td>Deteksi lonjakan trafik &amp; peringatan operasional</td><td>Public / Key</td></tr>
            <tr><td><span class="method post">POST</span></td><td class="mono">/api/v1/ai/track</td><td>Pelacakan perilaku guest (view, search, chat, filter)</td><td>write:track</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/ai/recommendations</td><td>Rekomendasi personal lintas toko per sessionId</td><td>read:analytics</td></tr>
            <tr><td><span class="method get">GET</span></td><td class="mono">/api/v1/security/config</td><td>Daftar IP Allowlist &amp; API Key (masked)</td><td>admin:security</td></tr>
            <tr><td><span class="method post">POST</span></td><td class="mono">/api/v1/security/ip-allowlist</td><td>Tambah IP/CIDR ke allowlist</td><td>admin:security</td></tr>
            <tr><td><span class="method post">POST</span></td><td class="mono">/api/v1/security/api-keys</td><td>Generate API Key baru dengan scope</td><td>admin:security</td></tr>
          </tbody>
        </table>
      </div>
    </section>
  </div>

  <script>
    const notice = (msg) => { const el=document.getElementById('notice'); el.textContent=msg; el.style.display='block'; };
    async function load() {
      const pSec = fetch('/api/v1/security/config').then(r => r.json()).then(s => {
        document.getElementById('k-ip').textContent = s.ipAllowlist.length;
        document.getElementById('k-keys').textContent = s.apiKeys.length;
        document.getElementById('ip-body').innerHTML = s.ipAllowlist.map(i =>
          `<tr><td class="mono">${i.cidr}</td><td>${i.label}</td><td><button class="btn-del" onclick="delIp('${i.cidr}')">Hapus</button></td></tr>`
        ).join('');
        document.getElementById('key-body').innerHTML = s.apiKeys.map(k =>
          `<tr><td>${k.name}</td><td class="mono">${k.masked}</td><td class="mono">${k.scope}</td><td><button class="btn-del" onclick="delKey('${k.id}')">Revoke</button></td></tr>`
        ).join('');
      }).catch(() => {});
      const pReady = fetch('/health/ready').then(r => r.json()).then(r => {
        document.getElementById('s-ready').textContent = 'ready • ' + r.storage;
        document.getElementById('k-storage').textContent = r.storage === 'analytics-snapshot' ? 'snapshot' : r.storage;
        document.getElementById('s-cat').textContent = 'catalog: ' + (r.catalogConnected ? 'online' : 'offline');
        document.getElementById('d-cat').className = 'dot ' + (r.catalogConnected ? '' : 'warn');
      }).catch(() => {});
      const pOv = fetch('/api/v1/analytics/overview').then(r => r.json()).then(o => {
        document.getElementById('k-prod').textContent = o.kpis?.totalProducts ?? '-';
      }).catch(() => {});
      await Promise.all([pSec, pReady, pOv]);
    }
    window.delIp = async (cidr) => {
      await fetch('/api/v1/security/ip-allowlist/' + encodeURIComponent(cidr), { method:'DELETE' });
      notice('IP ' + cidr + ' dihapus dari allowlist.'); load();
    };
    window.delKey = async (id) => {
      await fetch('/api/v1/security/api-keys/' + encodeURIComponent(id), { method:'DELETE' });
      notice('API key berhasil di-revoke.'); load();
    };
    document.getElementById('ip-form').onsubmit = async (e) => {
      e.preventDefault();
      const cidr = document.getElementById('ip-val').value.trim();
      const label = document.getElementById('ip-label').value.trim() || 'Allowed Rule';
      const r = await fetch('/api/v1/security/ip-allowlist', { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({cidr,label}) });
      if (!r.ok) { const j = await r.json().catch(()=>({})); notice(j.detail || 'Gagal menambah IP'); return; }
      document.getElementById('ip-val').value=''; document.getElementById('ip-label').value='';
      notice('IP ' + cidr + ' ditambahkan ke allowlist.'); load();
    };
    document.getElementById('key-form').onsubmit = async (e) => {
      e.preventDefault();
      const name = document.getElementById('key-name').value.trim();
      const scope = document.getElementById('key-scope').value;
      const r = await fetch('/api/v1/security/api-keys', { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({name,scope}) });
      const j = await r.json().catch(()=>({}));
      if (!r.ok) { notice(j.detail || 'Gagal membuat API key'); return; }
      document.getElementById('key-name').value='';
      notice('API Key baru dibuat (simpan sekarang): ' + j.plainKey); load();
    };
    load();
  </script>
</body>
</html>
"""
