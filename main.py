import os
from heapq import heappush, heappop

INF = 1 << 62


def main():
    names = os.listdir("/input")
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Build CSR adjacency: head (n+1), to_arr, w_arr.
    deg = [0] * (n + 1)
    idx = 3
    for _ in range(m):
        deg[nums[idx] + 1] += 1
        idx += 3
    head = [0] * (n + 1)
    s = 0
    for i in range(n):
        s += deg[i + 1]
        head[i + 1] = s
    to_arr = [0] * m
    w_arr = [0] * m
    cur = head[:-1][:]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        p = cur[u]
        to_arr[p] = nums[idx + 1]
        w_arr[p] = nums[idx + 2]
        cur[u] = p + 1
        idx += 3

    # Group queries by source, then by target (dedupe repeated pairs).
    qsrc = {}
    idx = 3 + 3 * m
    for qi in range(q):
        s0 = nums[idx]
        t0 = nums[idx + 1]
        idx += 2
        d = qsrc.get(s0)
        if d is None:
            qsrc[s0] = {t0: [qi]}
        else:
            slots = d.get(t0)
            if slots is None:
                d[t0] = [qi]
            else:
                slots.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    tgt = [0] * n
    token = 0
    push = heappush
    pop = heappop

    for src, tmap in qsrc.items():
        token += 1
        remaining = 0
        for t0 in tmap:
            if t0 == src:
                for qi in tmap[t0]:
                    ans[qi] = 0
            else:
                tgt[t0] = token
                remaining += 1
        if remaining == 0:
            continue
        dist[src] = 0
        heap = [(0, src)]
        visited = [src]
        while heap:
            d0, u = pop(heap)
            if d0 != dist[u]:
                continue
            if tgt[u] == token:
                for qi in tmap[u]:
                    ans[qi] = d0
                remaining -= 1
                if remaining == 0:
                    break
            h0 = head[u]
            h1 = head[u + 1]
            for p in range(h0, h1):
                v = to_arr[p]
                nd = d0 + w_arr[p]
                if nd < dist[v]:
                    if dist[v] == INF:
                        visited.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in visited:
            dist[v] = INF

    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as f:
        f.write(out)
    os._exit(0)


main()
