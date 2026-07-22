import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "_toolkit"))
import run_ce_extra as R
R.run(6, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
print("built paper 6")
