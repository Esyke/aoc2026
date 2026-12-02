from operator import indexOf

nav_string = "roygbv"
better_list = list()

def display_list(my_list):
    print("--------------------------------------")
    for line in my_list:
        print(line)


def read_file(file_name):
    with open(f"inputs/{file_name}", "r") as f:
        for next_line in f:
            points = list("r" + next_line.strip())
            return points


def do_stuff(points):
    counter = 0
    for x in range(0, len(points)-1):
        counter+=distance(points[x], points[x+1])
    return counter


def distance(a, b):
    start = indexOf(nav_string, a)
    end = indexOf(nav_string, b)
    d = 0
    if start < end:
        d = end-start
    else:
        d = end-start + len(nav_string)
    return d


def fill_better_list(points):
    better_list.append(points[0])
    points.remove(better_list[0])
    while len(points) > 0:
        best_char = better_list[len(better_list)-1]
        best_next_i = indexOf(nav_string, best_char)
        while best_char not in points:
            best_next_i -= 1
            best_char = nav_string[best_next_i]

        better_list.append(best_char)
        points.remove(best_char)


def day2_part1():
    # points = read_file("day2small.txt")
    points = read_file("day2.txt")

    final_sum_1 = do_stuff(points)
    display_list(points)
    print("-----")

    print(final_sum_1)


def day2_part2():
    # points = read_file("day2small.txt")
    points = read_file("day2.txt")

    fill_better_list(points)
    final_sum_2 = do_stuff(better_list)
    print("-----")

    print(final_sum_2)


if __name__ == "__main__":
    # day2_part1()
    day2_part2()
