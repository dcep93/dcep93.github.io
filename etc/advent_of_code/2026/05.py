# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "7e68a92c68139afdaf68b12df5566715"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool

    @classmethod
    def run(cls):
        ops = cls.txt.split(" ")
        nums = set([0])
        for _ in range(3):
            for num in list(nums):
                for op in ops:
                    next_num = cls.get_next_num(num, op)
                    nums.add(next_num)
        return sum(nums)

    @classmethod
    def get_next_num(cls, num, op):
        if op == '[bksp]':
            op = '[/10]'
        if op == '[oct]':
            return int(oct(num)[2:])
        if '->' in op:
            parts = op.split('->')
            return int(str(num).replace(parts[0][1:], parts[1][:-1]))
        if '/' in op:
            return num // int(op[2:-1])
        if '*' in op:
            return num * int(op[2:-1])
        else:
            for char in op[1:-1]:
                num = num * 10 + int(char)
            return num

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
        ops = cls.txt.split(" ")
        nums = set([0])
        keep_going = True
        while keep_going:
            keep_going = False
            for num in list(nums):
                for op in ops:
                    next_num = cls.get_next_num(num, op)
                    if len(str(next_num)) > 4:
                        continue
                    if next_num not in nums:
                        nums.add(next_num)
                        keep_going = True
        return sum(nums)



EXAMPLE = """
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


main()
