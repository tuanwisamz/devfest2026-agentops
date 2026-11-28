import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

# Stop solutions/agent.py from building a live agent (and calling GCP) at import time
os.environ.setdefault("AGENT_ENGINE_RUNTIME", "true")
