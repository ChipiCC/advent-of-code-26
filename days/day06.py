"""Advent of Code 2026 - day 06."""

from collections import deque
from math import isqrt

from aoc.types import Answer

ANSWER_1: Answer | None = None
ANSWER_2: Answer | None = None


def part1(data: str) -> Answer:
    lines = data.split()

    # Map id-connections
    id_connections = {}
    for line in lines:
        light_id, connected_ids = line.split("-")
        if light_id not in id_connections:
            id_connections[light_id] = set()

        for connected_id in connected_ids.split(","):
            if connected_id not in id_connections:
                id_connections[connected_id] = set()

            id_connections[light_id].add(connected_id)
            id_connections[connected_id].add(light_id)

    # Table is n x n
    id_length = len(id_connections)
    table_size = isqrt(id_length) # sqr rounded down

    # Corners have only two connections
    corners = []
    for id in id_connections:
        if len(id_connections[id]) == 2:
            corners.append(id)
            
    first_corner = corners[0]
    # Map with distance from first corner to each id
    from_first = {first_corner: 0} 

    ids_to_connect = [first_corner]
    next_id_index = 0
    # While ids to connect
    while next_id_index < len(ids_to_connect):
        current = ids_to_connect[next_id_index]
        next_id_index += 1
        # Check all id connected to the current one
        for neighbor_id in id_connections[current]:
            if neighbor_id not in from_first:
                # Neightbord is current + 1
                from_first[neighbor_id] = from_first[current] + 1
                # Add to map
                ids_to_connect.append(neighbor_id)

    # Pick a corner adjacent to the first one
    second_corner = None
    for corner in corners:
        if from_first[corner] == table_size - 1:
            second_corner = corner
            break
    # Distance from second corner
    from_second = {second_corner: 0}
    ids_to_connect = [second_corner]
    next_id_index = 0
    # This should be a function but im lazy
    while next_id_index < len(ids_to_connect):
        current_id = ids_to_connect[next_id_index]
        next_id_index += 1

        for neighbor_id in id_connections[current_id]:
            if neighbor_id not in from_second:
                from_second[neighbor_id] = from_second[current_id] + 1
                ids_to_connect.append(neighbor_id)

    # Build empty grid
    grid = []
    for _ in range(table_size):
        row = []
        for _ in range(table_size):
            row.append("")
        grid.append(row)

    # Place ids in coords
    for id in id_connections:
        # From first corner is row + col
        row_plus_column = from_first[id]
        # Second adjacent corner is the end of the X axis
        # From that corner, the distance to an id is:
        # row + (size - 1 - column)
        #
        # Subtracting both distances cancels the row and leaves twice
        # the column:
        #
        #   (row + column + (size - 1))
        # - (row + (size - 1 - column))
        # = 2 * column
        #
        # Therefore, dividing that result by 2 gives the column.
        # Jajajajaja sure xD I did this by myself jjajaja :S
        column = (
            row_plus_column
            + (table_size - 1)
            - from_second[id]
        ) // 2

        # We already know row + column, we can get the row
        # by subtracting the column from that value
        row = row_plus_column - column
        grid[row][column] = id

    middle = (table_size - 1) // 2
    middle_id = grid[middle][middle] 
    
    return middle_id


def part2(data: str) -> Answer:
    lines = data.split()

    # Map id-connections
    id_connections = {}
    for line in lines:
        light_id, connected_ids = line.split("-")
        if light_id not in id_connections:
            id_connections[light_id] = set()

        for connected_id in connected_ids.split(","):
            if connected_id not in id_connections:
                id_connections[connected_id] = set()

            id_connections[light_id].add(connected_id)
            id_connections[connected_id].add(light_id)

    # Table is n x n
    id_length = len(id_connections)
    table_size = isqrt(id_length) # sqr rounded down

    # Corners have only two connections
    corners = []
    for id in id_connections:
        if len(id_connections[id]) == 2:
            corners.append(id)
            
    first_corner = corners[0]
    # Map with distance from first corner to each id
    from_first = {first_corner: 0} 

    ids_to_connect = [first_corner]
    next_id_index = 0
    # While ids to connect
    while next_id_index < len(ids_to_connect):
        current = ids_to_connect[next_id_index]
        next_id_index += 1
        # Check all id connected to the current one
        for neighbor_id in id_connections[current]:
            if neighbor_id not in from_first:
                # Neightbord is current + 1
                from_first[neighbor_id] = from_first[current] + 1
                # Add to map
                ids_to_connect.append(neighbor_id)

    # Pick a corner adjacent to the first one
    second_corner = None
    for corner in corners:
        if from_first[corner] == table_size - 1:
            second_corner = corner
            break
    # Distance from second corner
    from_second = {second_corner: 0}
    ids_to_connect = [second_corner]
    next_id_index = 0

    while next_id_index < len(ids_to_connect):
        current_id = ids_to_connect[next_id_index]
        next_id_index += 1

        for neighbor_id in id_connections[current_id]:
            if neighbor_id not in from_second:
                from_second[neighbor_id] = from_second[current_id] + 1
                ids_to_connect.append(neighbor_id)

    # Build empty grid
    grid = []
    for _ in range(table_size):
        row = []
        for _ in range(table_size):
            row.append("")
        grid.append(row)

    # Place ids in coords
    for id in id_connections:
        # From first corner is row + col
        row_plus_column = from_first[id]
        # Second adjacent corner is the end of the X axis
        # From that corner, the distance to an id is:
        # row + (size - 1 - column)
        #
        # Subtracting both distances cancels the row and leaves twice
        # the column:
        #
        #   (row + column + (size - 1))
        # - (row + (size - 1 - column))
        # = 2 * column
        #
        # Therefore, dividing that result by 2 gives the column.
        # Jajajajaja sure xD I did this by myself jjajaja :S
        column = (
            row_plus_column
            + (table_size - 1)
            - from_second[id]
        ) // 2

        # We already know row + column, we can get the row
        # by subtracting the column from that value
        row = row_plus_column - column
        grid[row][column] = id

    # Store the internal position of every id
    positions = {}

    for row in range(table_size):
        for column in range(table_size):
            id = grid[row][column]
            positions[id] = (row, column)

    # Coordinates
    targets = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    def orient(position, swap, row_sign, column_sign):
        row, column = position

        # Swap axes if needed
        if swap:
            row, column = column, row

        # Apply reflections.
        return row_sign * row, column_sign * column

    # Try all 8 rotations/reflections
    target_coords = ()
    for swap in (False, True):
        for row_sign in (1, -1):
            for column_sign in (1, -1):
                # Orient light 1 and calculate the translation needed
                # to put it at its target coordinate
                first_row, first_column = orient(
                    positions["1"], swap, row_sign, column_sign
                )

                offset_row = targets["1"][0] - first_row
                offset_column = targets["1"][1] - first_column

                # Check whether lights 2 and 3 also land correctly
                second_row, second_column = orient(
                    positions["2"], swap, row_sign, column_sign
                )

                third_row, third_column = orient(
                    positions["3"], swap, row_sign, column_sign
                )

                second_ok = (
                    second_row + offset_row,
                    second_column + offset_column,
                ) == targets["2"]

                third_ok = (
                    third_row + offset_row,
                    third_column + offset_column,
                ) == targets["3"]

                if second_ok and third_ok:
                    # Apply the same transformation to light 2026
                    target_row, target_column = orient(
                        positions["2026"], swap, row_sign, column_sign
                    )

                    final_row = target_row + offset_row
                    final_column = target_column + offset_column

                    target_coords = (final_row, final_column)
    
    return target_coords