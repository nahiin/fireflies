#!/usr/bin/env python3
# fireflies - a field of fireflies blinking at random that slowly start blinking together
#
# each firefly has its own little clock. when the clock fills up it flashes and starts over.
# when one flashes, the ones close by see it and their clocks get pushed forward,
# more if they were almost ready to flash anyway.
# that's the whole trick, and after a while the whole field blinks at once.

import argparse
import math
import random
import shutil
import sys
import time

COUNT = 120     # how many fireflies
REACH = 20      # how far away a flash can be seen
PULL = 0.03     # how much a flash pushes the neighbours' clocks
SPEED = 0.02    # how fast the clocks tick


class Firefly:
    def __init__(self, w, h):
        self.x = random.uniform(0, w - 1)
        self.y = random.uniform(0, h - 1)
        self.clock = random.random()
        self.speed = SPEED * random.uniform(0.98, 1.02)  # nobody is exactly the same
        self.glow = 0
        self.neighbours = []


def find_neighbours(flies):
    for a in flies:
        # terminal letters are about twice as tall as wide, so y counts double
        a.neighbours = [b for b in flies
                        if b is not a and math.hypot(a.x - b.x, (a.y - b.y) * 2) < REACH]


def step(flies):
    ready = []
    for f in flies:
        f.glow = max(0, f.glow - 1)
        f.clock += f.speed
        if f.clock >= 1:
            ready.append(f)

    flashed = set()
    while ready:
        f = ready.pop()
        if f in flashed:
            continue
        flashed.add(f)
        f.clock = 0
        f.glow = 3
        for n in f.neighbours:
            if n in flashed:
                continue  # just flashed, too tired to care
            n.clock += PULL * n.clock  # almost ready? pushed harder
            if n.clock >= 1:
                ready.append(n)  # one flash can set off the next one
    return len(flashed)


def togetherness(flies):
    # put every clock on a circle and see how bunched up they are. 1 = all the same
    x = sum(math.cos(2 * math.pi * f.clock) for f in flies)
    y = sum(math.sin(2 * math.pi * f.clock) for f in flies)
    return math.hypot(x, y) / len(flies)


def draw(flies, w, h, night, sync):
    grid = [[" "] * w for _ in range(h)]
    for f in flies:
        if f.glow == 3:
            ch = "\033[93m*\033[0m"
        elif f.glow > 0:
            ch = "\033[33m+\033[0m"
        else:
            ch = "\033[90m.\033[0m"
        grid[int(f.y)][int(f.x)] = ch
    bar = "#" * int(sync * 20)
    status = f" night {night:<6} together [{bar:<20}] {sync * 100:3.0f}%"
    if sync > 0.95:
        status += "   everyone's blinking together now :)"
    # \033[K wipes the rest of the line so the old message doesn't stick around
    sys.stdout.write("\033[H" + "\n".join("".join(row) for row in grid) + "\n" + status + "\033[K")
    sys.stdout.flush()


def main():
    global REACH, PULL
    parser = argparse.ArgumentParser(description="fireflies that slowly learn to blink together")
    parser.add_argument("-n", "--count", type=int, default=COUNT, help="how many fireflies")
    parser.add_argument("-r", "--reach", type=float, default=REACH, help="how far a flash can be seen")
    parser.add_argument("-p", "--pull", type=float, default=PULL, help="how much a flash pushes the others")
    parser.add_argument("-s", "--seed", type=int, help="same seed = same night every time")
    args = parser.parse_args()
    REACH, PULL = args.reach, args.pull
    if args.seed is not None:
        random.seed(args.seed)

    cols, rows = shutil.get_terminal_size()
    w, h = cols, rows - 2
    flies = [Firefly(w, h) for _ in range(args.count)]
    find_neighbours(flies)

    sys.stdout.write("\033[2J\033[?25l")  # clear screen, hide cursor
    night = 0
    try:
        while True:
            step(flies)
            night += 1
            draw(flies, w, h, night, togetherness(flies))
            time.sleep(0.05)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\033[?25h\n")  # cursor back


if __name__ == "__main__":
    main()
