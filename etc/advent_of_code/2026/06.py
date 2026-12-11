# cdr && cd dcep93.github.io/etc/advent_of_code/2026 && echo && python3 01.py

import hashlib
import pathlib


def main():
    log_part_1 = part1.answer_md5 == "351b33587c5fdd93bd42ef7ac9995a28"
    part1.main(should_log=log_part_1, use_example=False)
    if not log_part_1:
        part2.main(should_log=True, use_example=False)


class part1:
    answer_md5 = ""
    should_log: bool

    @classmethod
    def run(cls):
        d = cls.get_d()
        for _ in range(1000):
            outers = set([x for x in d if len(d[x]) < 4])
            if len(outers) == 1:
                return list(outers)[0]
            for a in outers:
                for b in d[a]:
                    if b not in outers:
                        d[b].remove(a)
                del d[a]
        return None

    @classmethod
    def get_d(cls):
        from collections import defaultdict
        d = defaultdict(set)
        for line in cls.get_lines():
            a, bs = line.split('-')
            for b in bs.split(','):
                a,b = int(a), int(b)
                d[a].add(b)
                d[b].add(a)
        return dict(d)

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
        d = cls.get_d()
        edges = {i:j for i,j in d.items() if len(j) < 4}
        corner = sorted([i for i in edges if len(edges[i]) == 2])[0]
        coords = {}
        coords[corner] = (0, 0)
        col, row = sorted(list(edges[corner]))
        for i in range(1, len(edges)):
            coords[col] = (0, i)
            adj = edges[col]
            if len(adj) <= 2:
                break
            col = [i for i in adj if i in edges and i not in coords][0]
        for x in range(1, len(edges)):
            cell = row
            for y in range(len(edges)):
                coords[cell] = (x, y)
                next_cell_list = [
                    i for i in d[cell]
                    if i not in coords and
                    len([j for j in d[i] if j in coords]) == 2
                ]
                if len(next_cell_list) == 0:
                    break
                cell = next_cell_list[0]
            adj = edges[row]
            if len(adj) <= 2:
                break
            row = [i for i in adj if i not in coords][0]

        key = {
            # 1: (11, 20),
            # 2: (10, 22),
            # 3: (12, 20),
            # -1: 7,

            1: (47, 30),
            2: (29, 59),
            3: (56, 35),
            -1: 2026,
        }

        cx12 = coords[1][0] - coords[2][0]
        cy12 = coords[1][1] - coords[2][1]
        kx12 = key[1][0] - key[2][0]
        ky12 = key[1][1] - key[2][1]

        cx13 = coords[1][0] - coords[3][0]
        cy13 = coords[1][1] - coords[3][1]
        kx13 = key[1][0] - key[3][0]
        ky13 = key[1][1] - key[3][1]

        # cx23 = coords[2][0] - coords[3][0]
        # cy23 = coords[2][1] - coords[3][1]
        # kx23 = key[2][0] - key[3][0]
        # ky23 = key[2][1] - key[3][1]

        # a*cx12 + b*cy12 = kx12
        # c*cx12 + d*cy12 = ky12

        # a*cx13 + b*cy13 = kx13
        # c*cx13 + d*cy13 = ky13

        # [a, b][cx12,cx13] = [kx12, kx13]
        # [c, d][cy12,cy13]   [ky12, ky13]

        import numpy as np

        C = np.array([[cx12, cx13], [cy12, cy13]])
        K = np.array([[kx12, kx13], [ky12, ky13]])

        A = np.linalg.solve(C.T, K.T).T

        a, b, c, d = [float(i) for i in A.flatten()]

        x_0 = key[1][0] - ((coords[1][0]*a) + (coords[1][1]*b))
        y_0 = key[1][1] - ((coords[1][0]*c) + (coords[1][1]*d))

        cell = coords[key[-1]]

        x_cell = x_0 + ((cell[0]*a) + (cell[1]*b))
        y_cell = y_0 + ((cell[0]*c) + (cell[1]*d))

        return (x_cell, y_cell)




EXAMPLE = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


main()
