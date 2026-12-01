
all_ids = dict()
max_ids = list()
min_ids = list()

def display_list(my_list):
    print("--------------------------------------")
    for line in my_list:
        print(line)

def read_file(file_name):
    with open(f"inputs/{file_name}", "r") as f:
        for next_line in f:
            next_num = int(next_line)
            if next_num in all_ids.keys():
                all_ids[next_num]+=1
            else:
                all_ids[next_num]=1

def search_ids(num):
    for i in range(num):
        my_max = -1
        my_max_id = -1
        for k, v in all_ids.items():
            if v > my_max and k not in max_ids:
                my_max = v
                my_max_id = k
        max_ids.append(my_max_id)
    total = 1
    for i in max_ids:
        total = total * i
    return total

def search_ids2(num):
    for i in range(num):
        my_min = -1
        my_min_id = -1
        for k, v in all_ids.items():
            if (v < my_min or my_min == -1) and k not in min_ids:
                my_min = v
                my_min_id = k
        min_ids.append(my_min_id)
    total = 1
    for i in min_ids:
        total = total * i
    return total


def day1_part1():
    # read_file("day1small.txt")
    read_file("day1.txt")

    final_sum_1 = search_ids(3)
    display_list(all_ids)
    print("-----")
    # display_list(max_ids)
    print("-----")

    print(final_sum_1)

def day1_part2():
    # read_file("day1small.txt")
    read_file("day1.txt")

    final_sum_2 = search_ids2(3)
    display_list(all_ids)
    print("-----")
    # display_list(min_ids)
    print("-----")

    print(final_sum_2)

if __name__ == "__main__":
    day1_part1()
    # day1_part2()
