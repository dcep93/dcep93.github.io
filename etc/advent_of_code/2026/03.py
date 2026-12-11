# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "6faa8040da20ef399b63a72d0e4ab575"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool
    txt: str

    @classmethod
    def run(cls):
        lines = cls.get_lines()
        count = 0
        for i, line in enumerate(lines):
            for j, char in enumerate(line):
                if char == '#':
                    count += cls.count_from_corner(i, j, lines)
        return count

    @classmethod
    def count_from_corner(cls, i, j, lines):
        line = lines[i]
        count = 0
        for size in range(1, len(line) - j):
            if size < len(lines) - i:
                if line[j+size] == '#':
                    if lines[i+size][j] == '#':
                        if lines[i+size][j+size] == '#':
                            count += 1
        return count

    ###

    @classmethod
    def main(cls, *, should_log, use_example):
        cls.should_log = should_log

        if use_example:
            cls.txt = EXAMPLE[1:-1]
        else:
            with open(f"./{pathlib.Path(__file__).stem}.txt") as fh:
                cls.txt = fh.read()

        rval = cls.run()
        rval_md5 = cls.md5(rval)
        assert use_example or cls.answer_md5 == "" or cls.answer_md5 == rval_md5
        cls.log(rval)
        if not use_example:
            cls.log(f"hash: {rval_md5}")

    @classmethod
    def get_lines(cls):
        return cls.txt.split("\n")

    @classmethod
    def log(cls, str):
        if cls.should_log:
            print(str)

    @classmethod
    def md5(cls, value):
        num_str = str(value)
        num_bytes = num_str.encode("utf-8")
        m = hashlib.md5()
        m.update(num_bytes)
        return m.hexdigest()


class part2(part1):
    answer_md5 = ""

    @classmethod
    def count_from_corner(cls, i, j, lines):
        line = lines[i]
        count = 0
        for x in range(1, len(line) - j):
            for y in range(len(lines) - i):
                if cls.get_char(i+y, j+x, lines) == '#':
                    if cls.get_char(i+y+x, j-y+x, lines) == '#':
                        if cls.get_char(i+x, j-y, lines) == '#':
                            count += 1
        return count

    @classmethod
    def get_char(cls, y, x, lines):
        if y < 0 or y >= len(lines): return None
        if x < 0 or x >= len(lines[y]): return None
        return lines[y][x]


EXAMPLE = """
#######
#######
#######
#######
#######
#######
#######
"""


main()
