import json, time, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from game_engine import load_world, new_state, apply_actions
W=load_world(); start=time.perf_counter(); s=new_state(W); results=apply_actions(s,W,[{"action":"move","direction":"north"},{"action":"take","item":"herb"},{"action":"move","direction":"south"},{"action":"move","direction":"east"},{"action":"buy","item":"potion"}]); output={"note":"No supplied sample sessions or walkthrough were present; this is a local smoke walkthrough.","action_accuracy":None,"rule_violations":sum(not x["success"] for x in results),"state_matching":None,"walkthrough_results":results,"latency_ms":round((time.perf_counter()-start)*1000,2)}; open("eval_results.json","w",encoding="utf-8").write(json.dumps(output,indent=2)); print(json.dumps(output,indent=2))
