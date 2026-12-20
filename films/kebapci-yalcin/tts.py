# Runs the engine's tts_align.py with the session CA bundle trusted by edge-tts.
import os, sys, runpy
import edge_tts.network as n
ca = os.environ.get("SSL_CERT_FILE")
if ca and os.path.exists(ca):
    n.SSL_CTX.load_verify_locations(ca)
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
script = os.path.join(root, "core", "audio", "tts_align.py")
sys.path.insert(0, os.path.dirname(script))
sys.argv = [script] + sys.argv[1:]
runpy.run_path(script, run_name="__main__")
