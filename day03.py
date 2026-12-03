def get_points(map: list[str]) -> set[tuple[int, int]]:
    points = set()

    h = len(map)
    w = len(map[0])

    # find all points on the map
    for y in range(h):
        for x in range(w):
            if map[y][x] == "#":
                points.add((x, y))

    return points


def count_rects(map: list[str]) -> int:
    points = get_points(map)

    # 1. find all the "#"
    # 2. lets say we start with horizontal line from one # to another #
    # 3. for each of these ends we look if they have vertical sets
    # 4. for each line try to build two other lines with the same width - we dont need to construct 4th line
    #    so really the check is
    #    for point p (top left)  : x   y
    #                (top right) : x+n y
    #                (bot left)  : x   y+m
    #                (bot right) : x+n y+m
    #    note the n and m here must be the same value

    counter = 0

    for px, py in points:  # top left
        for cx, cy in points: # top right


            n = cx - px # a side length, must be everywhere the same, ITS A SQUARE

            if (cy == py
                and n>0  # make sure we are not on the same point
                and (px, py+n) in points # bot left
                and (cx, py+n) in points): # bot right
                counter += 1


    return counter




def count_rects_rotated(map: list[str]) -> int:
    points = get_points(map)

    counter = 0

    for px, py in points:
        for cx, cy in points:

            # a side diff
            dx = cx - px
            dy = cy - py


            if (
                (px != cx or py != cy)
                and (px-dy, py+dx) in points  # bot left
                and (cx-dy, cy+dx) in points  # bot right
            ):

                counter += 1


    return counter // 4



map = [
    "#...#",
    ".....",
    ".....",
    ".....",
    "#...#"
]

map = [


"#.###",
".##.#",
"##.##",
".#.#.",
".##.#"
]

map = [list(row) for row in map]



with open("in/03.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

print(count_rects(lines))
# print(count_rects(map))
print(count_rects_rotated(lines))
