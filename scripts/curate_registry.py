import json
from pathlib import Path

# Set paths and reference blocks, items with respective blocks.json and items.json
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
SOURCE_DIR = DATA_DIR / "pc" / "26.1"
TAG_GROUPS_PATH = DATA_DIR / "tag_groups.json"


def load_json(path):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


# Define a group of tags that represent certain blocks.
# For example, an oak log can be used as a building as well fuel for furnace. Coal can be used as fuel for furnace as well, but not building.
# oat_log: ["building", "fuel", ...]
# coal: ["fuel"]
# stone: ["building"]
def load_tag_groups():
    return {tag: set(members) for tag, members in load_json(TAG_GROUPS_PATH).items()}


def get_tags(object_name, tag_groups):
    """Obtain linked tags from blocks and items. Refers to tag_groups."""
    tags = []
    for tag, members in tag_groups.items():
        if object_name in members:
            tags.append(tag)
    return sorted(tags)


def main():
    blocks = load_json(SOURCE_DIR / "blocks.json")
    items = load_json(SOURCE_DIR / "items.json")
    tag_groups = load_tag_groups()

    # Define lookup loops for blocks and items respectively
    block_lookup = {block["name"]: block for block in blocks}
    item_lookup = {item["name"]: item for item in items}

    # Curate the registry of blocks
    registry = {}
    supported_objects = set().union(*tag_groups.values())

    for object_name in sorted(supported_objects):

        block = block_lookup.get(object_name)
        item = item_lookup.get(object_name)

        source = item if item is not None else block

        if source is None:
            raise ValueError(f"Unknown object: {object_name}")

        registry[object_name] = {
            "display_name": source["displayName"],
            "is_block": block is not None,
            "is_item": item is not None,
            "stack_size": item["stackSize"] if item is not None else None,
            "tags": get_tags(object_name, tag_groups)
        }

    # Save the registry file
    with open(DATA_DIR / "registry.json", "w", encoding="utf-8") as file:
        json.dump(registry, file, indent=4)

    print(f"Generated registry with {len(registry)} objects.")


if __name__ == "__main__":
    main()
