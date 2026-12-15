import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with open(ROOT / "data" / "registry.json", encoding="utf-8") as file:
    registry = json.load(file)

# functions to check the environment registry
def get_object_info(object_id):
    """Obtain the object information from registry"""
    return registry.get(object_id)

def object_exists(object_id):
    """Check if object is in the registry"""
    return object_id in registry

def is_placeable(object_id):
    """Check if the object is a block and placeable"""
    return registry.get(object_id, {}).get("is_block", False)


def find_objects(tag):
    """Return the names of all objects with the given tag"""
    matches = []
    for key, value in registry.items():
        if tag in value["tags"]:
            matches.append(key)
    return matches
