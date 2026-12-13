import os

T1 = bytes.maketrans(b"#.\nSE", b"01011")
TF = bytes.maketrans(b"#.\nSE", b"\x01\x00\x01\x00\x00")


def bitboard(chunk, r, c):
    w = c + 1
    n = len(chunk)
    openm = int(chunk.translate(T1), 2)
    fa = 1 << (n - 1 - chunk.find(83))
    fb = 1 << (n - 1 - chunk.find(69))
    aa = openm ^ fa
    ab = openm ^ fb
    d = 0
    while fa and fb:
        fa = ((fa << 1) | (fa >> 1) | (fa << w) | (fa >> w)) & aa
        d += 1
        if fa & fb:
            return d
        if not fa:
            break
        aa ^= fa
        fb = ((fb << 1) | (fb >> 1) | (fb << w) | (fb >> w)) & ab
        d += 1
        if fa & fb:
            return d
        ab ^= fb
    return -1


def flat(chunk, r, c):
    w = c + 1
    grid = b"#" * w + chunk + b"#" * w
    s = grid.find(83)
    e = grid.find(69)
    vis = bytearray(grid.translate(TF))
    vis[s] = 1
    q = [s]
    append = q.append
    head = 0
    d = 0
    while head < len(q):
        end = len(q)
        d += 1
        while head < end:
            p = q[head]
            head += 1
            np = p - 1
            if not vis[np]:
                if np == e:
                    return d
                vis[np] = 1
                append(np)
            np = p + 1
            if not vis[np]:
                if np == e:
                    return d
                vis[np] = 1
                append(np)
            np = p - w
            if not vis[np]:
                if np == e:
                    return d
                vis[np] = 1
                append(np)
            np = p + w
            if not vis[np]:
                if np == e:
                    return d
                vis[np] = 1
                append(np)
    return -1


def solve(data):
    i = data.find(b"\n")
    t = int(data[:i])
    pos = i + 1
    ans = []
    append = ans.append
    for _ in range(t):
        j = data.find(b"\n", pos)
        line = data[pos:j]
        sp = line.find(b" ")
        r = int(line[:sp])
        c = int(line[sp + 1:])
        pos = j + 1
        chunk = data[pos:pos + r * (c + 1)]
        pos += r * (c + 1)
        cells = r * c
        sample = chunk[:1536]
        if cells > 400 and sample.count(b"#") * 25 > len(sample) * 11:
            append(flat(chunk, r, c))
        else:
            append(bitboard(chunk, r, c))
    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    try:
        name = os.listdir("/input")[0]
    except (FileNotFoundError, IndexError, NotADirectoryError):
        os.write(1, solve(open(0, "rb").read()))
        return
    data = open("/input/" + name, "rb").read()
    out = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    open("/output/" + out, "wb").write(solve(data))


main()
