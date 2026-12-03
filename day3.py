my_map = list()
tree = '#'
dirt = '.'
tree_coordinates = list()
squares = list()

def display_list(my_list):
    print("--------------------------------------")
    for line in my_list:
        print(line)


def read_file(file_name):
    with open(f"inputs/{file_name}", "r") as f:
        for next_line in f:
            my_map.append(list(next_line.strip()))


def count_squares():
    counter = 0
    for row in range(0, len(my_map)-1):
        for corner_1 in range(0, len(my_map[row])-1):
            if my_map[row][corner_1] == dirt:
                continue

            for corner_2 in range (corner_1+1, len(my_map[row])):
                if my_map[row][corner_2] == dirt:
                    continue

                if is_square(row, corner_1, corner_2):
                    counter += 1
    return counter


def is_square(row, c1, c2):
    squareness = False
    side = c2 - c1
    if row + side < len(my_map):
        squareness = (my_map[row+side][c1] == tree and my_map[row+side][c2] == tree)
    return squareness


def fill_coordinates_list():
    for row in range(0, len(my_map)):
        for column in range(0, len(my_map[row])):
            if my_map[row][column] == tree:
                tree_coordinates.append((row, column))


def find_distinct_squares():
    for x in range(0, len(tree_coordinates)-1):
        for y in range(x+1, len(tree_coordinates)):
            add_square(tree_coordinates[x], tree_coordinates[y])


def add_square(c1, c2):
    d_row = c2[0] - c1[0]
    d_col = c2[1] - c1[1]

    possible_c3_1 = (c1[0]+d_col, c1[1]-d_row)
    possible_c3_2 = (c1[0]-d_col, c1[1]+d_row)
    possible_c4_1 = (c2[0]+d_col, c2[1]-d_row)
    possible_c4_2 = (c2[0]-d_col, c2[1]+d_row)

    if is_valid_coordinate(possible_c3_1) and is_valid_coordinate(possible_c4_1):
        if is_tree(possible_c3_1) and is_tree(possible_c4_1):
            if not contains_square(c1, c2, possible_c3_1, possible_c4_1):
                squares.append((c1, c2, possible_c3_1, possible_c4_1))
    if is_valid_coordinate(possible_c3_2) and is_valid_coordinate(possible_c4_2):
        if is_tree(possible_c3_2) and is_tree(possible_c4_2):
            if not contains_square(c1, c2, possible_c3_2, possible_c4_2):
                squares.append((c1, c2, possible_c3_2, possible_c4_2))


def is_valid_coordinate(c):
    if 0 <= c[0] < len(my_map) and 0 <= c[1] < len(my_map[0]):
        return True
    return False


def contains_square(c1, c2, c3, c4):
    same = False
    for s in squares:
        for t in s:
            if is_same_tree(t, c1) or is_same_tree(t, c2) or is_same_tree(t, c3) or is_same_tree(t, c4):
                same = True
            else:
                same = False
                break
        if same:
            return same
    return same


def is_tree(c):
    if my_map[c[0]][c[1]] == tree:
        return True
    return False


def is_same_tree(t1, t2):
    if t1[0] == t2[0] and t1[1] == t2[1]:
        return True
    return False


def day3_part1():
    # read_file("day3small.txt")
    read_file("day3.txt")

    final_sum_1 = count_squares()
    # display_list(my_map)
    print("-----")

    print(final_sum_1)


def day3_part2():
    # read_file("day3small.txt")
    read_file("day3.txt")

    fill_coordinates_list()
    find_distinct_squares()
    final_sum_2 = len(squares)
    # display_list(my_map)
    # display_list(tree_coordinates)
    # print("-----")
    # display_list(squares)
    print("-----")

    print(final_sum_2)


if __name__ == "__main__":
    day3_part1()
    # day3_part2()
