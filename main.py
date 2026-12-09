import glob
import os
import sys
from collections import deque


def solve(data):
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + r]
        idx += r
        w = c + 2
        n = (r + 2) * w
        g = bytearray(b"#" * n)
        for ri in range(r):
            base = (ri + 1) * w + 1
            g[base:base + c] = rows[ri]
        s = g.find(83)  # 'S'
        e = g.find(69)  # 'E'
        dist = [-1] * n
        dist[s] = 0
        g[s] = 35  # mark S visited in the grid; one lookup per neighbour below
        dq = deque()
        dq.append(s)
        ans = -1
        ap = dq.append
        pl = dq.popleft
        while dq:
            cur = pl()
            if cur == e:
                ans = dist[cur]
                break
            d = dist[cur] + 1
            nm = cur - 1
            if g[nm] != 35:
                dist[nm] = d
                g[nm] = 35
                ap(nm)
            nm = cur + 1
            if g[nm] != 35:
                dist[nm] = d
                g[nm] = 35
                ap(nm)
            nm = cur - w
            if g[nm] != 35:
                dist[nm] = d
                g[nm] = 35
                ap(nm)
            nm = cur + w
            if g[nm] != 35:
                dist[nm] = d
                g[nm] = 35
                ap(nm)
        out.append(str(ans))
    return "\n".join(out) + "\n"


def main():
    indir = os.environ.get("MAZE_INPUT_DIR", "/input")
    files = glob.glob(os.path.join(indir, "*.in"))
    if files:
        with open(sorted(files)[0], "rb") as f:
            data = f.read()
        out_path = None
        outdir = os.environ.get("MAZE_OUTPUT_DIR", "/output")
        base = os.path.splitext(os.path.basename(files[0]))[0]
        out_path = os.path.join(outdir, base + ".out")
        res = solve(data)
        try:
            os.makedirs(outdir, exist_ok=True)
            with open(out_path, "w") as f:
                f.write(res)
        except OSError:
            sys.stdout.write(res)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
