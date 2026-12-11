# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "869417e10afeda67edfb93df757fa3fd"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool

    d: dict[str, str]

    @classmethod
    def run(cls):
        cls.d = {}
        for line in cls.get_lines():
            key, raw = line.split(" is ")
            cls.d[key] = raw
        return cls.get_val("SHOVEL")

    @classmethod
    def get_val(cls, key):
        if key not in cls.d:
            return None
        raw = cls.d[key]
        at_parts = raw.split("at ")
        if len(at_parts) > 1:
            coords = [int(i) for i in at_parts[1].split(",")]
            return coords
        from_parts = raw.split(" from ")
        if len(from_parts) > 1:
            ref = cls.get_val(from_parts[1])
            if ref is None:
                return None
            diff = [int(i) for i in from_parts[0].split(",")]
            return [ref[0] + diff[0], ref[1] + diff[1]]
        between_parts = raw.split("between ")[1].split(" and ")
        between_vals = [cls.get_val(k) for k in between_parts]
        if any(i is None for i in between_vals):
            return None
        return [
            (between_vals[0][0] + between_vals[1][0])//2,
            (between_vals[0][1] + between_vals[1][1])//2,
        ]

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
        cls.d = {}
        for line in cls.get_lines():
            key, raw = line.split(" is ")
            cls.d[key] = raw
        dd = {}
        for k in cls.d:
            v = cls.get_val(k)
            if v is None:
                continue
            dd[k] = v
        for i in sorted(dd.values()):
            print(i)
        print(len(dd), len(cls.d))
        cls.plot(dd)


    @classmethod
    def plot(cls, points):
        import matplotlib.pyplot as plt

        # points = {
        #     "A": (1, 3),
        #     "B": (4, 2),
        #     "C": (2, 5),
        #     "D": (6, 1),
        # }

        labels = list(points)
        x, y = zip(*points.values())

        fig, ax = plt.subplots()
        scatter = ax.scatter(x, y)

        annot = ax.annotate(
            "", xy=(0, 0), xytext=(10, 10),
            textcoords="offset points",
            bbox=dict(boxstyle="round", fc="white")
        )
        annot.set_visible(False)

        def hover(event):
            if event.inaxes == ax:
                hit, info = scatter.contains(event)
                if hit:
                    i = info["ind"][0]
                    annot.xy = (x[i], y[i])
                    annot.set_text(labels[i])
                    annot.set_visible(True)
                    fig.canvas.draw_idle()
                    return

            if annot.get_visible():
                annot.set_visible(False)
                fig.canvas.draw_idle()

        fig.canvas.mpl_connect("motion_notify_event", hover)

        ax.set_aspect("equal")
        plt.show()


EXAMPLE = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


main()
