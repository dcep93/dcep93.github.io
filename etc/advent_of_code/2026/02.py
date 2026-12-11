# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "f81dee42585b3814de199b2e88757f5c"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool
    txt: str

    order = 'roygbv'
    d = {j:i for i,j in enumerate(order)}

    @classmethod
    def run(cls):
        return cls.run_txt(cls.txt)

    @classmethod
    def run_txt(cls, txt):
        pos = 0
        count = 0
        for char in txt:
            next_pos = cls.d[char]
            steps = len(cls.order) - ((pos - next_pos) % len(cls.order))
            count += steps
            pos = next_pos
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
    def run(cls):
        txt = ''.join(sorted(
            cls.txt,
            key=lambda char: (len(cls.order) + cls.d[char] - 1) % len(cls.order),
            reverse=True,
        ))
        print(txt)
        return cls.run_txt(txt)



EXAMPLE = """
rybryb
"""


main()
