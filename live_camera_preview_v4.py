"""Reconstructed dual-camera web interface and scan server."""
import fcntl
import io
import json
import os
import selectors
import socket
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from flask import Flask, Response, jsonify

ROOT = Path(__file__).resolve().parent
SOCKET = ROOT / 'scan.sock'
app = Flask(__name__)
lock = threading.Lock()
state_lock = threading.Lock()
state = {'state': 'READY'}
cameras = []
worker = None

def update(**data):
    with state_lock:
        state.clear()
        state.update(data)

def stop_worker():
    global worker
    if worker is not None:
        worker.kill()
        worker.wait()
        worker = None

def scan():
    global worker
    if not lock.acquire(blocking=False):
        return {'state': 'BUSY'}
    try:
        update(state='SCANNING')
        with tempfile.TemporaryDirectory(prefix='scan-', dir=ROOT) as folder:
            paths = [str(Path(folder)/f'camera{i+1}.jpg') for i in range(2)]
            for camera, path in zip(cameras, paths):
                camera.capture_file(path)
            if worker is None or worker.poll() is not None:
                worker = subprocess.Popen([sys.executable, '-u', str(ROOT/'persistent_ai_worker.py')], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            worker.stdin.write((json.dumps({'images': paths})+'\n').encode())
            worker.stdin.flush()
            with selectors.DefaultSelector() as selector:
                selector.register(worker.stdout, selectors.EVENT_READ)
                if not selector.select(timeout=90):
                    raise TimeoutError('Recognition timed out')
                # Worker writes one JSON line per request.
                result = json.loads(worker.stdout.readline())
        result['state'] = 'UNKNOWN' if result.get('category') == 'unsorted' else 'RESULT'
        update(**result)
        return result
    except Exception:
        stop_worker()
        result = {'state':'ERROR','category':'unsorted','object':'unknown'}
        update(**result)
        return result
    finally:
        lock.release()

@app.get('/')
def index():
    return '''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>AI SmartBin</title><style>body{font:18px system-ui;background:#eef5f5;color:#123;padding:24px}main{max-width:1000px;margin:auto}img{width:48%;background:#ddd}button{padding:12px 30px}pre{white-space:pre-wrap}</style><main><h1>AI SmartBin — Live Preview</h1><p>Place one waste item in the scanning area.</p><img id="a" alt="Camera 1"><img id="b" alt="Camera 2"><p><button id="scan">Scan item</button></p><pre id="result">Ready</pre></main><script>const a=document.getElementById('a'),b=document.getElementById('b'),r=document.getElementById('result');let busy=false;async function refresh(){if(busy)return;busy=true;try{const s=await fetch('/status').then(x=>x.json());r.textContent=JSON.stringify(s,null,2);if(s.state!=='SCANNING'){a.src='/camera/0.jpg?t='+Date.now();b.src='/camera/1.jpg?t='+Date.now();}}finally{busy=false}}setInterval(refresh,1500);refresh();document.getElementById('scan').onclick=async()=>{await fetch('/scan',{method:'POST'});refresh()};</script>'''

@app.get('/camera/<int:index>.jpg')
def preview(index):
    if index not in (0,1) or not lock.acquire(blocking=False):
        return '', 503
    try:
        buffer = io.BytesIO()
        cameras[index].capture_file(buffer, format='jpeg')
        return Response(buffer.getvalue(), mimetype='image/jpeg', headers={'Cache-Control':'no-store'})
    finally:
        lock.release()

@app.get('/status')
def status():
    with state_lock:
        return jsonify(dict(state))

@app.post('/scan')
def web_scan():
    return jsonify(scan())

def socket_loop(server):
    while True:
        conn, _ = server.accept()
        with conn:
            try:
                conn.settimeout(5)
                command = conn.recv(64).strip()
                if command == b'STATUS':
                    with state_lock:
                        result = dict(state)
                elif command == b'SCAN':
                    result = scan()
                else:
                    result = {'state':'ERROR'}
                conn.sendall((json.dumps(result)+'\n').encode())
            except OSError:
                pass

def main():
    from picamera2 import Picamera2
    from werkzeug.serving import make_server
    with (ROOT/'smartbin.lock').open('a') as instance:
        fcntl.flock(instance, fcntl.LOCK_EX | fcntl.LOCK_NB)
        server = socket.socket(socket.AF_UNIX)
        try:
            SOCKET.unlink(missing_ok=True)
            server.bind(str(SOCKET))
            SOCKET.chmod(0o600)
            server.listen(4)
            for index in (0,1):
                camera = Picamera2(index)
                cameras.append(camera)
                camera.configure(camera.create_still_configuration(main={'size':(1640,1232)}))
                camera.start()
            threading.Thread(target=socket_loop,args=(server,),daemon=True).start()
            # Loopback by default; only expose on a trusted network intentionally.
            make_server(os.getenv('SMARTBIN_WEB_HOST','127.0.0.1'),8080,app,threaded=True).serve_forever()
        finally:
            server.close()
            SOCKET.unlink(missing_ok=True)
            stop_worker()
            for camera in cameras:
                camera.close()

if __name__ == '__main__':
    main()
