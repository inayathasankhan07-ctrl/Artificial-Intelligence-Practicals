# Blocks World Problem

blocks = {
    'A': {'on': 'table', 'clear': True},
    'B': {'on': 'A', 'clear': True},
    'C': {'on': 'table', 'clear': True}
}

def check_state(blocks):
    for block, state in blocks.items():
        if state['on'] != 'table' and state['on'] not in blocks:
            return False

        if state['on'] == block:
            return False

    for block in blocks:
        if blocks[block]['on'] != 'table':
            below = blocks[block]['on']
            if blocks[below]['clear']:
                return False

    return True

print("Blocks World State:")
for block, state in blocks.items():
    print(block, "on", state['on'], "Clear:", state['clear'])

if check_state(blocks):
    print("Valid stacking state")
else:
    print("Invalid stacking state")
