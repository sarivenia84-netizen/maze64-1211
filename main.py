# 64-Maze Blitz: flat padded-grid BFS with early exit on E.
import os

TBL = bytes.maketrans(b'#SE.', b'#...')


def main():
    fid = os.listdir('/input')[0]
    with open('/input/' + fid, 'rb') as f:
        data = f.read().split(b'\n')
    res = []
    rapp = res.append
    p = 0
    t = int(data[p])
    p += 1
    for _ in range(t):
        r, c = map(int, data[p].split())
        p += 1
        W = c + 2
        grid = bytearray(b'#' * W)
        s = e = -1
        for _r in range(r):
            row = data[p]
            p += 1
            base = len(grid)
            sj = row.find(83)
            ej = row.find(69)
            grid += b'#'
            grid += row[:c].translate(TBL)
            grid += b'#'
            if sj >= 0:
                s = base + 1 + sj
            if ej >= 0:
                e = base + 1 + ej
        grid += b'#' * W
        d = 0
        cur = [s]
        grid[s] = 35
        ans = -1
        found = False
        while cur and not found:
            nxt = []
            ap = nxt.append
            d += 1
            for u in cur:
                v = u - 1
                gv = grid[v]
                if gv == 46:
                    if v == e:
                        ans = d
                        found = True
                        break
                    grid[v] = 35
                    ap(v)
                v = u + 1
                gv = grid[v]
                if gv == 46:
                    if v == e:
                        ans = d
                        found = True
                        break
                    grid[v] = 35
                    ap(v)
                v = u - W
                gv = grid[v]
                if gv == 46:
                    if v == e:
                        ans = d
                        found = True
                        break
                    grid[v] = 35
                    ap(v)
                v = u + W
                gv = grid[v]
                if gv == 46:
                    if v == e:
                        ans = d
                        found = True
                        break
                    grid[v] = 35
                    ap(v)
            cur = nxt
        rapp(ans)
    outdir = '/output'
    os.makedirs(outdir, exist_ok=True)
    with open(outdir + '/' + fid[:-3] + '.out', 'w') as f:
        f.write('\n'.join(map(str, res)))
        f.write('\n')


main()

