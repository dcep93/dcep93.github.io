# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "305ddad049f65a2c241dbb6e6f746c54"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool

    @classmethod
    def run(cls):
        return sum([cls.count_line(line) for line in cls.get_lines()])

    @classmethod
    def count_line(cls, line):
        for num_m1 in range(len(line)):
            num = num_m1 + 1
            if cls.works(line, num):
                return num

    @classmethod
    def works(cls, line, num):
        for i in range(num):
            vals = set([line[j] for j in range(i, len(line), num)])
            if '?' in vals:
                vals.remove('?')
            if len(vals) > 1:
                return False
        return True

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
    def run(cls):
        return cls.count_line(cls.txt.replace('\n', ''))


EXAMPLE = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


main()
