from game_engine import load_world, new_state, action, apply_actions
W=load_world()
def test_movement_and_lock():
    s=new_state(W); assert action(s,W,{"action":"move","direction":"north"})[0]; assert not action(s,W,{"action":"move","direction":"east"})[0]; s["inventory"].append("key"); assert action(s,W,{"action":"move","direction":"east"})[0]; assert "key" not in s["inventory"]
def test_inventory_conservation_and_limit():
    s=new_state(W); s["room_items"]["village"]=["key"]; assert action(s,W,{"action":"take","item":"key"})[0]; assert action(s,W,{"action":"drop","item":"key"})[0]; assert len(s["inventory"])==0; s["room_items"]["village"]=["a","b","c","d","e","f"]; assert sum(action(s,W,{"action":"take","item":x})[0] for x in ["a","b","c","d","e","f"])==5
def test_health_coins_trade_and_win_loss():
    s=new_state(W); s["room"]="shop"; assert action(s,W,{"action":"buy","item":"potion"})[0]; assert s["coins"]==2; assert action(s,W,{"action":"sell","item":"potion"})[0]; assert s["coins"]==6; s["room"]="gate"; s["room_items"]["gate"]=["treasure"]; assert action(s,W,{"action":"take","item":"treasure"})[0] and s["status"]=="won"; s["status"]="playing"; s["health"]=0; assert not action(s,W,{"action":"look"})[0]
def test_multi_action_stops_after_failure():
    s=new_state(W); r=apply_actions(s,W,[{"action":"move","direction":"north"},{"action":"take","item":"missing"},{"action":"move","direction":"south"}]); assert len(r)==2 and s["room"]=="forest"
