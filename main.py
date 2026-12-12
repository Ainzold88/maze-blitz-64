# 64-Maze Blitz: fastest exact shortest-path solver for 64 grid mazes.
# Reads /input/<id>.in (the only file in /input) and writes /output/<id>.out.
# Falls back to stdin/stdout when /input is absent (public sample check).
import os
import sys

# translate table: '#' -> 1 (blocked), every other byte -> 0 (open)
_TAB = bytes(35) + b"\x01" + bytes(220)


def bfs(g, s, e, w):
    """Breadth-first search on a wall-padded flat grid.

    g: bytes grid, padded with a '#' border so no bounds checks are needed.
    s, e: flat indices of start and exit. w: padded row width.
    Returns fewest 4-directional steps, or -1 if unreachable.
    """
    vis = bytearray(g.translate(_TAB))
    vis[s] = 1
    q = [s]
    ap = q.append
    head = 0
    d = 0
    while head < len(q):
        end = len(q)
        while head < end:
            cur = q[head]
            head += 1
            if cur == e:
                return d
            u = cur - w
            if not vis[u]:
                vis[u] = 1
                ap(u)
            dn = cur + w
            if not vis[dn]:
                vis[dn] = 1
                ap(dn)
            l = cur - 1
            if not vis[l]:
                vis[l] = 1
                ap(l)
            r = cur + 1
            if not vis[r]:
                vis[r] = 1
                ap(r)
        d += 1
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        in_name = names[0]
        with open("/input/" + in_name, "rb") as f:
            data = f.read()
    else:
        in_name = None
        data = sys.stdin.buffer.read()

    lines = data.split(b"\n")
    t = int(lines[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        r, c = lines[i].split()
        i += 1
        R = int(r)
        C = int(c)
        wall = b"#" * (C + 2)
        rows = [wall]
        ra = rows.append
        for _ in range(R):
            # '#' border left/right: neighbours never leave the grid
            ra(b"#" + lines[i] + b"#")
            i += 1
        rows.append(wall)
        g = b"".join(rows)
        s = g.find(b"S")
        e = g.find(b"E")
        ap(str(bfs(g, s, e, C + 2)))

    text = "\n".join(out) + "\n"
    if in_name is not None:
        out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + out_name, "wb") as f:
            f.write(text.encode())
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
