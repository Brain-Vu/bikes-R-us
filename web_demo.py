"""Standalone React web interface for the Bikes R Us database demonstration.

Run with: python solution/web_demo.py
The UI calls the existing demo operations in backend.py; no sample data is used.
"""

from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import StringIO
import json
from pathlib import Path
import threading
from urllib.parse import urlparse

import backend


HOST = "127.0.0.1"
PORT = 8000
operation_lock = threading.Lock()

OPERATIONS = {
    "tables": ("Print database tables", backend.print_tables),
    "create": ("Create tables", backend.create_tables),
    "drop": ("Drop all tables", backend.drop_tables),
    "seed": ("Insert initial data", backend.insert_initial_data),
    "parts": ("Show parts used across creations", backend.getAllPartsAcrossCreations),
    "groups-count": ("Count created groups", backend.getUserCreatedGroupCount),
    "tires": ("Show 26-inch tire IDs", backend.get26InchTireIDs),
    "populated-groups": ("Show groups with two or more members", backend.getPopulatedGroups),
    "users-groups": ("Show users and their groups", backend.getUsersAndGroups),
    "update": ("Update part 34 to threaded", backend.updatePart34ToThreaded),
}

PAGE = r'''<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="theme-color" content="#f4f5f1" />
  <script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
  <script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
  <script src="https://unpkg.com/@babel/standalone/babel.min.js"></script>
  <style>
    :root{font-family:'Buenos Aires',sans-serif;color:#182722;background:#f4f5f1;font-synthesis:none;text-rendering:optimizeLegibility;--ink:#182722;--muted:#748079;--line:#e5e9e2;--green:#256b4b;--soft:#eaf1eb;--panel:#fff;--orange:#dd8152}
    *{box-sizing:border-box}body{margin:0;min-width:320px}button{font:inherit;cursor:pointer}.shell{max-width:1320px;margin:auto;padding:0 42px 60px}.topbar{height:78px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between}.brand{display:flex;align-items:center;gap:12px;font-family:Assistant,sans-serif;font-weight:800;letter-spacing:-.5px}.brand-mark{width:36px;height:36px;border-radius:12px;background:var(--green);color:#fff;display:grid;place-items:center;font-size:18px}.brand small{display:block;font:500 10px 'Buenos Aires',sans-serif;color:var(--muted);letter-spacing:1.4px;margin-top:2px}.top-right{display:flex;align-items:center;gap:12px}.connection{font-size:12px;color:var(--muted);display:flex;align-items:center;gap:8px;padding:9px 12px;border:1px solid var(--line);border-radius:99px;background:#fff}.dot{width:8px;height:8px;border-radius:50%;background:#d6a347}.dot.live{background:#52a879;box-shadow:0 0 0 3px #52a87920}.refresh{border:1px solid var(--line);background:#fff;border-radius:50%;height:36px;width:36px;color:#53635b}.hero{padding:52px 0 28px;display:flex;align-items:flex-end;justify-content:space-between;gap:20px}.eyebrow{font:500 11px 'Buenos Aires',sans-serif;color:var(--green);letter-spacing:1.6px;text-transform:uppercase}.hero h1{font:800 clamp(32px,4vw,50px)/1.08 Assistant,sans-serif;letter-spacing:-2.2px;margin:11px 0 10px}.hero p{max-width:560px;color:var(--muted);font-size:15px;line-height:1.65;margin:0}.live-pill{white-space:nowrap;background:var(--soft);border-radius:8px;padding:10px 14px;color:#3f6651;font:500 11px 'Buenos Aires',sans-serif}.section-head{display:flex;justify-content:space-between;align-items:center;margin:25px 0 14px}.section-head h2{font:700 17px Assistant,sans-serif;margin:0;letter-spacing:-.3px}.section-head span{font:11px 'Buenos Aires',sans-serif;color:#89948d}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.card{background:var(--panel);border:1px solid var(--line);border-radius:13px;padding:18px;min-height:145px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .18s,border-color .18s,box-shadow .18s}.card:hover{transform:translateY(-2px);border-color:#cdd8cf;box-shadow:0 8px 22px #1733230a}.card-top{display:flex;justify-content:space-between;align-items:flex-start}.icon{width:34px;height:34px;border-radius:10px;background:#f0f3ee;display:grid;place-items:center;font-size:16px}.num{font:11px 'Buenos Aires',sans-serif;color:#a3ada6}.card h3{font:700 14px Assistant,sans-serif;margin:13px 0 4px}.card p{font-size:12px;color:var(--muted);margin:0;line-height:1.45}.run{margin-top:14px;border:0;background:transparent;color:var(--green);padding:0;font-size:12px;font-weight:700;display:flex;align-items:center;gap:7px}.run:hover{color:#154a32}.run:disabled{opacity:.5;cursor:wait}.arrow{font-size:16px;transition:transform .16s}.run:hover .arrow{transform:translateX(3px)}.info-card{background:#edf2eb;border:1px solid #e1e9df;border-radius:13px;padding:21px 23px;display:flex;align-items:flex-start;gap:16px;margin-top:26px}.info-icon{font-size:19px}.info-card h3{font:700 13px Assistant,sans-serif;margin:0 0 7px}.info-card p{font-size:12px;line-height:1.65;color:#64746a;margin:0}.output-wrap{margin-top:28px;animation:appear .22s ease-out}@keyframes appear{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}.output-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:11px}.output-head h2{font:700 16px Assistant,sans-serif;margin:0}.output-head button{border:0;background:none;color:var(--muted);font-size:12px;padding:7px}.terminal{background:#1c2823;color:#d9e3da;border-radius:12px;overflow:hidden;box-shadow:0 12px 28px #17291d14}.terminal-bar{height:39px;border-bottom:1px solid #ffffff12;display:flex;align-items:center;gap:6px;padding:0 14px}.terminal-bar i{width:7px;height:7px;border-radius:50%;background:#dc7f69}.terminal-bar i:nth-child(2){background:#d9b95e}.terminal-bar i:nth-child(3){background:#69a879}.terminal-label{font:10px 'Buenos Aires',sans-serif;color:#899b8d;margin-left:7px}.terminal pre{font:12px/1.75 'Buenos Aires',sans-serif;white-space:pre-wrap;overflow:auto;max-height:420px;padding:17px 20px;margin:0}.footer{margin-top:28px;border-top:1px solid var(--line);padding-top:17px;display:flex;justify-content:space-between;color:#929d95;font-size:11px}.footer span:last-child{font-family:'Buenos Aires',sans-serif}@media(max-width:760px){.shell{padding:0 20px 36px}.hero{padding-top:38px;display:block}.live-pill{display:inline-block;margin-top:18px}.grid{grid-template-columns:repeat(2,1fr)}.topbar{height:68px}}@media(max-width:480px){.grid{grid-template-columns:1fr}.card{min-height:130px}.connection{font-size:0;gap:0;padding:11px}.dot{width:9px;height:9px}.hero h1{letter-spacing:-1.6px}.footer{gap:12px;flex-direction:column}}
    .popup-backdrop{position:fixed;inset:0;z-index:20;background:rgba(15,24,19,.54);display:grid;place-items:center;padding:22px;animation:appear .2s ease-out}.popup-card{position:relative;max-width:min(760px,94vw);max-height:86vh;border-radius:14px;overflow:hidden;background:#fff;box-shadow:0 24px 80px #101a14aa}.popup-link{display:block;line-height:0}.popup-image{display:block;max-width:100%;max-height:86vh;object-fit:contain}.popup-close{position:absolute;right:10px;top:10px;z-index:1;width:38px;height:38px;border:0;border-radius:50%;background:rgba(20,28,23,.82);color:#fff;font-size:25px;line-height:1;display:grid;place-items:center;box-shadow:0 2px 8px #0004}.popup-close:hover{background:#111}
  </style>
</head>
<body><div id="root"></div>
<script type="text/babel">
const {useEffect,useState}=React;
const actions=[
 {id:'tables',icon:'▤',title:'Print database tables',desc:'Inspect records and column names across all nine tables.'},
 {id:'create',icon:'＋',title:'Create tables',desc:'Create the Bikes R Us schema when tables do not exist.'},
 {id:'drop',icon:'⌫',title:'Drop all tables',desc:'Remove all Bikes R Us tables and their data. Requires confirmation.'},
 {id:'seed',icon:'↥',title:'Insert initial data',desc:'Load the demonstration records into the connected database.'},
 {id:'parts',icon:'⚙',title:'Parts across creations',desc:'See which bike parts are used in saved creations.'},
 {id:'groups-count',icon:'◉',title:'Count created groups',desc:'Get the total number of groups in the database.'},
 {id:'tires',icon:'◉',title:'26-inch tire IDs',desc:'Find tire parts with a 26-inch width.'},
 {id:'populated-groups',icon:'♧',title:'Groups with 2+ members',desc:'List group IDs with at least two members.'},
 {id:'users-groups',icon:'♙',title:'Users and their groups',desc:'View user profile details and group memberships.'},
 {id:'update',icon:'✎',title:'Update part 34',desc:'Set steering part 34 to threaded in the database.'},
];
function App(){
 const [health,setHealth]=useState({loading:true,connected:false});const [busy,setBusy]=useState('');const [result,setResult]=useState(null);const [popupOpen,setPopupOpen]=useState(false);
 async function check(){setHealth({loading:true,connected:false});try{const r=await fetch('/api/health');const d=await r.json();setHealth({loading:false,...d})}catch(e){setHealth({loading:false,connected:false,error:e.message})}}
 useEffect(()=>{check()},[]);
 useEffect(()=>{if(popupOpen)return;const delay=30000+Math.random()*30000;const timer=window.setTimeout(()=>setPopupOpen(true),delay);return()=>window.clearTimeout(timer)},[popupOpen]);
 async function run(action){if(action.id==='drop'&&!window.confirm('Drop all Bikes R Us database tables? This permanently deletes their data.'))return;setBusy(action.id);setResult(null);try{const r=await fetch('/api/run/'+action.id,{method:'POST'});const d=await r.json();setResult({title:action.title,text:d.output||d.error||'Operation completed.',ok:r.ok&&!d.error})}catch(e){setResult({title:action.title,text:e.message,ok:false})}finally{setBusy('')}}
 return <main className="shell"><header className="topbar"><div className="brand"><img className="brand-mark" src="/logo.png" alt="Bikes R Us logo" style={{width:300,height:300,borderRadius:11,objectFit:'contain',background:'transparent'}}/></div><div className="top-right"><div className="connection"><span className={'dot '+(health.connected?'live':'')}></span>{health.loading?'Checking database':health.connected?'MySQL connected':'Database unavailable'}</div><button className="refresh" onClick={check} title="Check database connection" aria-label="Check database connection">↻</button></div></header>
 <section className="hero"><div><div className="eyebrow">Cycling community · data operations</div><h1>Database demonstration</h1><p>Explore the Bikes R Us community and bike building database. Run an operation to query or update the live MySQL database.</p></div><span className="live-pill">● &nbsp; LIVE DATABASE</span></section>
 <div className="section-head"><h2>Operations</h2><span>10 AVAILABLE</span></div><section className="grid">{actions.map((a,i)=><article className="card" key={a.id}><div><div className="card-top"><div className="icon">{a.icon}</div><span className="num">{String(i+1).padStart(2,'0')}</span></div><h3>{a.title}</h3><p>{a.desc}</p></div><button className="run" disabled={!!busy} onClick={()=>run(a)}>{busy===a.id?'Running…':'Run operation'} <span className="arrow">→</span></button></article>)}</section>
 <aside className="info-card"><span className="info-icon">ⓘ</span><div><h3>Project overview</h3><p>Bikes R Us is a cycling community and bike building database. It brings together users and profiles, groups and memberships, community posts, bike parts, and saved bike creations with their components. Operations run against the configured MySQL database.</p></div></aside>
 {result&&<section className="output-wrap"><div className="output-head"><h2>{result.ok?'Operation complete':'Operation result'} · {result.title}</h2><button onClick={()=>setResult(null)}>Dismiss ×</button></div><div className="terminal"><div className="terminal-bar"><i/><i/><i/><span className="terminal-label">MYSQL · RESULT</span></div><pre>{result.text}</pre></div></section>}
 <footer className="footer"><span>BIKES R US · DATABASE DEMONSTRATION</span><span>CONNECTED DATA · NO SAMPLE RESULTS</span></footer>{popupOpen&&<div className="popup-backdrop" role="dialog" aria-modal="true" aria-label="Sponsored offer"><button className="popup-close" onClick={()=>setPopupOpen(false)} aria-label="Close popup">×</button><a className="popup-link" href="https://www.utahtrikes.com/RECENTTRIKE-4987008_TrisledRotoveloVelomobile.ht" aria-label="View the Utah Trikes Rotovelo"><img className="popup-image" src="/popup.jpeg" alt="Utah Trikes featured offer"/></a></div>}</main>
}
ReactDOM.createRoot(document.getElementById('root')).render(<App/>);
</script></body></html>'''


class DemoHandler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/":
            body = PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        if path == "/logo.png":
            logo_path = Path(__file__).with_name("logo.png")
            try:
                body = logo_path.read_bytes()
            except FileNotFoundError:
                self.send_json(404, {"error": "logo.png was not found beside web_demo.py"})
                return
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "public, max-age=3600")
            self.end_headers()
            self.wfile.write(body)
            return
        if path == "/popup.jpeg":
            popup_path = Path(__file__).with_name("popup.jpeg")
            try:
                body = popup_path.read_bytes()
            except FileNotFoundError:
                self.send_json(404, {"error": "popup.jpeg was not found beside web_demo.py"})
                return
            self.send_response(200)
            self.send_header("Content-Type", "image/jpeg")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "public, max-age=3600")
            self.end_headers()
            self.wfile.write(body)
            return
        if path == "/api/health":
            connection = None
            try:
                connection = backend.mysql.connector.connect(
                    host=backend.db_host,
                    user=backend.db_user,
                    password=backend.db_pass,
                    database=backend.db_name,
                    connection_timeout=5,
                )
                self.send_json(200, {"connected": bool(connection.is_connected())})
            except Exception as exc:
                self.send_json(200, {"connected": False, "error": str(exc)})
            finally:
                if connection is not None and connection.is_connected():
                    connection.close()
            return
        self.send_json(404, {"error": "Not found"})

    def do_POST(self):
        path = urlparse(self.path).path
        operation_id = path.removeprefix("/api/run/")
        if not path.startswith("/api/run/") or operation_id not in OPERATIONS:
            self.send_json(404, {"error": "Unknown database operation"})
            return
        _label, function = OPERATIONS[operation_id]
        captured = StringIO()
        try:
            # backend.py writes results to stdout, so capture that output for the UI.
            # Serialize calls because redirect_stdout changes process-wide stdout.
            with operation_lock, redirect_stdout(captured):
                function()
            output = captured.getvalue().strip()
            self.send_json(200, {"output": output or "Operation completed."})
        except Exception as exc:
            output = captured.getvalue().strip()
            self.send_json(500, {"output": output, "error": str(exc)})

    def log_message(self, _format, *_args):
        return


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), DemoHandler)
    print(f"Bikes R Us database demo ready at http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Bikes R Us demo.")
    finally:
        server.server_close()
