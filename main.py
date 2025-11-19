import copy

START_BALANCE = 10
ROWS = 2
COLS = 4

ITEMS = {
    'r': {'price': 25, 'volume': 3},
    'p': {'price': 15, 'volume': 2},
    'a': {'price': 15, 'volume': 2},
    'm': {'price': 20, 'volume': 2},
    'i': {'price': 5, 'volume': 1},
    'k': {'price': 15, 'volume': 1},
    'x': {'price': 20, 'volume': 3},
    't': {'price': 25, 'volume': 1},
    'f': {'price': 15, 'volume': 1},
    'd': {'price': 10, 'volume': 1},
    's': {'price': 20, 'volume': 2},
    'c': {'price': 20, 'volume': 2}
}


def balance(items, points, start_balance):
    all_points = sum(value['price'] for value in items.values())
    current_balance = 2 * points - all_points + start_balance
    return current_balance


def gen_table(items, max_volume, sickness=False):
    items = copy.deepcopy(items)

    if sickness:
        max_volume -= 1
        del items['d']

    table = [[0 for _ in range(max_volume)] for _ in range(len(items))]

    for row, (_, value) in enumerate(items.items()):
        price = value['price']
        volume = value['volume']

        for limit_volume in range(1, max_volume + 1):
            col = limit_volume - 1

            if row == 0:
                table[row][col] = 0 if volume > limit_volume else price
            else:
                previous_price = table[row - 1][col]
                if volume > limit_volume:
                    table[row][col] = previous_price
                else:
                    used = 0 if col < volume else table[row - 1][col - volume]
                    new_price = used + price
                    table[row][col] = max(new_price, previous_price)

    return table, table[-1][max_volume - 1], max_volume, items


def gen_bin(table, max_volume, items):
    keys = list(items.keys())
    volumes = [items[k]['volume'] for k in keys]
    bin_values = [0] * len(items)

    col = max_volume - 1

    for row in range(len(keys) - 1, -1, -1):
        volume = volumes[row]
        current_value = table[row][col]

        if row == 0:
            if current_value != 0:
                bin_values[row] = 1
            break

        previous_value = table[row - 1][col]

        if current_value != previous_value:
            bin_values[row] = 1
            col -= volume

            if col < 0:
                break

    return bin_values


def gen_weapons(items, bin_values, sickness):
    weapons = {}

    if sickness:
        weapons['d'] = {'price': 10, 'volume': 1}

    for i, (key, value) in enumerate(items.items()):
        if bin_values[i] == 1:
            weapons[key] = value

    weapons = dict(
        sorted(weapons.items(), key=lambda x: x[1]['volume'], reverse=True)
    )

    return weapons


def gen_inventory(weapons, rows, cols, current_balance):
    inventory = []

    for key, value in weapons.items():
        for _ in range(value['volume']):
            inventory.append(key)

    while len(inventory) < rows * cols:
        inventory.append(' ')

    for r in range(rows):
        row_items = inventory[r * cols:(r + 1) * cols]
        completed_row = ','.join(f'[{item}]' for item in row_items)
        print(completed_row)

    print(f'Итоговые очки выживания: {current_balance}')


if __name__ == '__main__':
    max_volume = ROWS * COLS
    sickness = True

    table, points, max_volume, items = gen_table(ITEMS, max_volume, sickness)
    current_balance = balance(items, points, START_BALANCE)
    bin_values = gen_bin(table, max_volume, items)
    weapons = gen_weapons(items, bin_values, sickness)
    gen_inventory(weapons, ROWS, COLS, current_balance)
