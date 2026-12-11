import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    with open(in_path, "rb") as f:
        data = f.read()
    # Fast parse: one lazy int stream over the split bytes.
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if m < n - 1:
        # Fewer edges than a spanning tree needs: cannot be connected.
        ans = -1
    else:
        # Pack each edge into one int: (w << 34) | (u << 17) | v.
        # n <= 50000 < 2**17, w < 2**62, so sorting these ints orders by
        # weight first, then u, then v -- exactly Kruskal's order, and
        # sorting ints is much faster than sorting (w, u, v) tuples.
        # Loops (u == v) can never join a tree, so drop them at parse time.
        edges = [(w << 34) | (u << 17) | v
                 for u, v, w in zip(it, it, it) if u != v]
        edges.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            w = e >> 34
            u = (e >> 17) & 131071
            v = e & 131071
            # find(u) with path halving, inlined (no per-edge calls)
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, names[0][:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(str(ans).encode())
        f.write(b"\n")
    os.chmod(out_path, 0o644)

main()
