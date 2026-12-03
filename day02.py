from operator import itemgetter
from collections import defaultdict


TRAIL = "roygbv"
#        012345
MOVES = dict(zip(TRAIL, range(len(TRAIL))))  # letters to idxes


def run_program(program: str) -> int:
    counter = 0
    pos = 0
    for letter in program:
        wanted = MOVES[letter]

        if pos == wanted:  # make sure we move, full circle
            step = len(TRAIL)
        elif pos < wanted:  # just move forward
            step = wanted - pos
        else:  # we need to finish cycle and start new one
            step = len(TRAIL) - pos + wanted

        pos = wanted
        counter += step

        # print(f"conuter after: {counter:2d}, step: {step}, position after: {pos}, letter: {letter}")

    return counter


def groupby(s: str) -> dict[str, int]:
    d = defaultdict(int)
    for c in s:
        d[c] += 1

    return d


def find_longest(program: str) -> int:

    print("START")
    # group by letters - we start from 'red' always
    # count the group sizes
    # find the relations between groups to have the longest breaks between them
    groups = groupby(program)
    print("groups:", groups)
    ks = list(groups.keys())
    ks.remove("r")


    path = 'r'
    pos = 0  # starts with RED

    counter = len(TRAIL)

    while ks:
        distances = {}

        # print("ks", ks)
        for k in ks:
            wanted = MOVES[k]

            if pos == wanted:
                continue

            if pos == wanted:  # make sure we move, full circle
                step = len(TRAIL)
            elif pos < wanted:  # just move forward
                step = wanted - pos
            else:  # we need to finish cycle and start new one
                step = len(TRAIL) - pos + wanted

            distances[k] = step

        # add current group to the counter
        current = TRAIL[pos]
        group_size = groups[current] - 1
        # print("adding", to_add, "for group size", group_size)
        counter += len(TRAIL) * group_size
        path += (group_size + 1) * current

        next_pos, step = (max(distances.items(), key=itemgetter(1)))
        # print("adding step", step)
        counter += step

        # print("distances", distances)
        # print("ks", ks)
        # print("np", next_pos)
        # print("path", path)
        ks.remove(next_pos)

        pos = MOVES[next_pos]


    current = TRAIL[pos]
    group_size = groups[current] - 1
    counter += len(TRAIL) * group_size

    return counter




# print(run_program('obbvb'))
# print(run_program('roygbv'))
# print(run_program('vbgyor'))
# print(run_program('vvvvvv'))


with open("in/02.txt", "r") as f:
    input = f.readlines()[0].strip()

# part 1
# print(run_program(input))

# part 2
# print(find_longest("rybryb"))
# print(find_longest("vrvbvg"))  # rvvvbg 33
print(find_longest("groovyyoyo"))  # 55
# g
print(find_longest("roygbvroygbvroygbv")) # 103
print(find_longest(input))
