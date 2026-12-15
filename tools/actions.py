from environment.registry import object_exists, is_placeable
from environment.world import world, inventory

def place_block(position, block_type):
    """
    Inserts the block_type into world position.
    Checks for validity of the block_type and if it is placeable before successful placement.
    """

    # convert position to a tuple so it can be used as a world key
    position = tuple(position)

    # check for block_type in registry
    if not object_exists(block_type):
        return {
            "success": False,
            "reason": "Unsupported object"
        }

    # check if block_type is_placeable
    if not is_placeable(block_type):
        return {
            "success": False,
            "reason": "Object is not a block and cannot be placed"
        }

    # check if the block is already in the world
    if position in world:
        return {
            "success": False,
            "reason": "Position is already occupied"
        }

    # check if we have enough inventory
    if inventory.get(block_type, 0) < 1:
        return {
            "success": False,
            "reason": "Not enough inventory"
        }

    # place block at given position
    world[position] = block_type
    inventory[block_type] -= 1

    return {
        "success": True,
        "block_type": block_type,
        "position": position
    }
