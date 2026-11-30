import yaml

def load_world(path="world.yaml"):
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)

def new_state(world):
    return {"room": world["start_room"], "inventory": [], "health": world["starting_health"], "coins": world["starting_coins"], "flags": {}, "status": "playing", "room_items": {name: list(data.get("items", [])) for name, data in world["rooms"].items()}}

def describe(state, world):
    room = world["rooms"][state["room"]]
    return room["description"] + " Exits: " + ", ".join(room["exits"].keys()) + "."

def action(state, world, item):
    kind = item.get("action")
    if state["health"] <= 0:
        state["status"] = "lost"
    if state["status"] != "playing": return False, "The game is already over."
    if kind == "look": return True, describe(state, world)
    if kind == "move":
        direction = item.get("direction", "").lower(); exits = world["rooms"][state["room"]]["exits"]
        if direction not in exits: return False, "You cannot go that way."
        locked = world.get("locked_exits", {}).get(f"{state['room']}:{direction}")
        if locked:
            required = locked["requires"]
            if required not in state["inventory"]: return False, f"The way is locked; you need the {required}."
            state["inventory"].remove(required)
        state["room"] = exits[direction]; return True, describe(state, world)
    if kind == "take":
        name = item.get("item", "").lower(); items = state["room_items"].get(state["room"], [])
        if name not in items: return False, "That item is not here."
        if len(state["inventory"]) >= world["inventory_limit"]: return False, "Your inventory is full."
        items.remove(name); state["inventory"].append(name)
        if name == world.get("win_item"): state["status"] = "won"
        return True, f"You picked up the {name}."
    if kind == "drop":
        name = item.get("item", "").lower()
        if name not in state["inventory"]: return False, "You do not have that item."
        state["inventory"].remove(name); state["room_items"][state["room"]].append(name); return True, f"You dropped the {name}."
    if kind == "use":
        name = item.get("item", "").lower()
        if name not in state["inventory"]: return False, "You do not have that item."
        if name == "herb": state["health"] = min(10, state["health"] + 2)
        elif name == "potion": state["health"] = min(10, state["health"] + 5)
        else: return False, "That item has no special use."
        state["inventory"].remove(name); return True, f"You used the {name}."
    if kind in ("buy", "sell"):
        name = item.get("item", "").lower(); data = world["items"].get(name)
        if state["room"] != world["shopkeeper"] or not data: return False, "The shopkeeper cannot trade that here."
        if kind == "buy":
            if state["coins"] < data["price"]: return False, "You do not have enough coins."
            if len(state["inventory"]) >= world["inventory_limit"]: return False, "Your inventory is full."
            state["coins"] -= data["price"]; state["inventory"].append(name); return True, f"You bought the {name}."
        if name not in state["inventory"]: return False, "You do not have that item."
        state["inventory"].remove(name); state["coins"] += data["sell_price"]; return True, f"You sold the {name}."
    if kind == "talk": return (True, "Shopkeeper: Welcome! I buy and sell useful items.") if state["room"] == world["shopkeeper"] else (False, "There is nobody here to talk to.")
    return False, "I do not understand that action."

def apply_actions(state, world, actions):
    results = []
    for item in actions:
        ok, message = action(state, world, item); results.append({"success": ok, "message": message})
        if not ok: break
    return results
