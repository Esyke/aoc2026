barcodes = list()
joker = '?'

def display_list(my_list):
    print("--------------------------------------")
    for line in my_list:
        print(line)


def read_file(file_name):
    with open(f"inputs/{file_name}", "r") as f:
        for next_line in f:
            barcodes.append(next_line.strip())


def read_file2(file_name):
    with open(f"inputs/{file_name}", "r") as f:
        long_string = ""
        for next_line in f:
            long_string += next_line.strip()
        barcodes.append(long_string)


def count_instructions():
    counter = 0
    for ins in barcodes:
        counter += find_min_instructions(ins)
    return counter


def find_min_instructions(instruction):
    for i in range(1, len(instruction)):
        if does_this_work(i, instruction):
            return i
    return len(instruction)


def does_this_work(num, instruction):
    split_ins = list()
    for i in range(0, len(instruction), num):
        if i + num > len(instruction):
            split_ins.append(instruction[i:len(instruction)])
            while len(split_ins[-1]) < num:
                split_ins[-1]+=joker
        else:
            split_ins.append(instruction[i:i+num])
    # print(f"{instruction} (l {len(instruction)}) splits of {num} length: {split_ins}")
    instruction_template = joker*num
    return fill_template(instruction_template, split_ins)


def fill_template(instruction_template, split_ins):
    for ins in range(0, len(instruction_template)):
        same_set = set([x[ins] for x in split_ins])
        # print(same_set)
        if not (len(same_set) == 1 or (len(same_set) == 2 and joker in same_set)):
           return False
    # print("nice")
    return True


def day4_part1():
    # read_file("day4small.txt")
    read_file("day4.txt")

    final_sum_1 = count_instructions()
    # display_list(barcodes)

    print("-----")
    print(final_sum_1)


def day4_part2():
    # read_file2("day4small2.txt")
    read_file2("day4.txt")

    final_sum_2 = count_instructions()
    # display_list(barcodes)

    print("-----")
    print(final_sum_2)


if __name__ == "__main__":
    day4_part1()
    # day4_part2()
