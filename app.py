#!/usr/bin/env python3
"""MYOM app: run python3 app.py then open http://127.0.0.1:8765
Teach from text/PDF, ask with citations, build LoRA dataset, export Ollama Modelfile, simulate hardware.
Standard library only for the app itself."""
import json,os,io
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import parse_qs
from myom_app.rag import Knowledge
from myom_app.dataset import make_lora_dataset,make_modelfile
KB=Knowledge(); KB.load('data/knowledge.json')
HTML="""<!doctype html><html><head><meta charset=utf-8><title>MYOM Make Your Own AI Model</title>
<style>body{font-family:system-ui;background:#0b0f14;color:#e8eef4;max-width:900px;margin:40px auto;padding:0 20px}
h1{color:#ffd700}textarea,input{width:100%;background:#141b24;color:#fff;border:1px solid #334;border-radius:8px;padding:10px}
button{background:#ffd700;border:0;padding:12px 22px;border-radius:8px;font-weight:700;cursor:pointer}
.card{background:#111922;border:1px solid #26303c;border-radius:12px;padding:18px;margin:18px 0}small{color:#9fb3c8}</style></head><body>
<h1>MYOM Player: Make Your Own AI Model</h1><p>CPU first, RAM 4-8 GB stable. GPU optional, lifts the ceiling. Teach, test, tune, export.</p>
<div class=card><h2>Custom Player</h2><p><b>Bundled model:</b> Qwen3-0.6B Q4 for RAM 4 GB, Qwen3-4B Q4 for RAM 8 GB, bigger when your GPU allows.</p>
<form method=post action=/ask><input name=q placeholder="Test your model now, ask anything from your taught books" required><br><br><button>Play / Test</button></form></div>
<div class=card><h2>1. Teach</h2><form method=post action=/teach><input name=source placeholder="Book or file name" required>
<textarea name=text rows=8 placeholder="Paste book, dissertation, or article text here" required></textarea><br><br><button>Teach MYOM</button></form></div>
<div class=card><h2>2. Ask</h2><form method=post action=/ask><input name=q placeholder="Ask your model" required><br><br><button>Ask</button></form><div id=ans>__ANS__</div></div>
<div class=card><h2>3. Tuning and export your model</h2><p>LoRA tuning exists: build dataset here, train with train_lora.py, pause and resume from checkpoint, export GGUF for Ollama.</p><form method=post action=/build><button>Build LoRA dataset + Ollama Modelfile</button></form>
<p><small>Then train: pip install torch transformers peft datasets accelerate, run train_lora.py. Or run the Modelfile with Ollama today.</small></p></div>
<div class=card><h2>4. Hardware simulator</h2><form method=post action=/sim>
RAM GB <input name=ram value=16> VRAM GB <input name=vram value=0> Model B <input name=model value=3> Tokens <input name=tokens value=5000000>
<br><br><button>Simulate</button></form><div>__SIM__</div></div>
<p><small>By RichKeyRick, T. Ricky Husny. MIT. Check every book and model license.</small></p></body></html>"""
def page(ans="",sim=""): return HTML.replace("__ANS__",ans).replace("__SIM__",sim).encode()
class H(BaseHTTPRequestHandler):
    def do_GET(self): self.send(page())
    def send(self,b):
        self.send_response(200); self.send_header('Content-Type','text/html; charset=utf-8'); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        n=int(self.headers.get('Content-Length',0)); d=parse_qs(self.rfile.read(n).decode())
        g=lambda k:d.get(k,[''])[0]
        if self.path=='/teach':
            total=KB.add(g('source'),g('text')); os.makedirs('data',exist_ok=True); KB.save('data/knowledge.json')
            self.send(page(f"<p>Taught. Knowledge chunks now: {total}</p>"))
        elif self.path=='/ask':
            hits=KB.ask(g('q'))
            ans=''.join(f"<p>{h['text']}<br><small>Source: {h['source']} score {h['score']}</small></p>" for h in hits) or "<p>No taught knowledge matches yet. Teach first.</p>"
            self.send(page(ans))
        elif self.path=='/build':
            os.makedirs('data',exist_ok=True); n=make_lora_dataset(KB,'data/lora.jsonl')
            open('Modelfile','w').write(make_modelfile('myom'))
            self.send(page(f"<p>Built data/lora.jsonl with {n} examples and Modelfile. Your model package is ready.</p>"))
        elif self.path=='/sim':
            import subprocess,sys
            out=subprocess.check_output([sys.executable,'simulator/myom_simulator.py','--ram',g('ram'),'--vram',g('vram'),'--model',g('model'),'--tokens',g('tokens')],text=True)
            self.send(page(sim=f"<pre>{out}</pre>"))
        else: self.send(page())
if __name__=='__main__':
    print("MYOM running at http://127.0.0.1:8765"); HTTPServer(('127.0.0.1',8765),H).serve_forever()
