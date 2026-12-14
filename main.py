import os

# Minimum vertex cover size = N - (maximum independent set size), so the
# solver searches for a maximum independent set over vertex bitmasks.
#
# Branch and bound (Tomita-style, on the complement graph):
#  - a vertex with at most one neighbour left is always taken into the
#    independent set: some maximum independent set contains it;
#  - otherwise the remaining vertices are partitioned greedily into
#    cliques (a colouring of the complement).  An independent set meets
#    each clique at most once, so the number of cliques bounds what can
#    still be gained; branching takes vertices from the last clique
#    first, dropping each from the candidate set after trying it;
#  - when that bound is loose and a degree-2 vertex v with non-adjacent
#    neighbours u, w exists, branch instead on the two cases some
#    maximum independent set must realise: it contains v, or it
#    contains both u and w (containing exactly one of u, w can be
#    swapped for v, and containing none of the three is not maximal).
# Connected components are solved separately and summed.  A greedy
# minimum-degree independent set seeds the bound on denser graphs,
# where it pays for itself; leaf reduction is skipped on dense graphs,
# where leaves essentially never appear before the bound closes.

BIT = [1 << i for i in range(40)]


def greedy_alpha(adj, verts):
    """Greedy independent set: repeatedly take a minimum-degree vertex."""
    p = verts
    cnt = 0
    while p:
        m = p
        bv = -1
        bd = 99
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & p).bit_count()
            if d < bd:
                bd = d
                bv = v
                if d == 0:
                    break
            m &= m - 1
        cnt += 1
        p &= ~(adj[bv] | BIT[bv])
    return cnt


def alpha_component(adj, verts, avgdeg):
    """Size of a maximum independent set inside the vertex mask `verts`."""
    best = greedy_alpha(adj, verts) if avgdeg >= 8 else 0
    do_leaf = avgdeg <= 10

    def expand(p, cur, adj=adj, BIT=BIT):
        nonlocal best
        pc = p.bit_count()
        deg2v = -1
        deg2nb = 0
        if do_leaf:
            while p:
                if cur + pc <= best:
                    return
                m = p
                lf = -1
                lfnb = 0
                deg2v = -1
                while m:
                    lsb = m & -m
                    v = lsb.bit_length() - 1
                    nb = adj[v] & p
                    d = nb.bit_count()
                    if d <= 1:
                        lf = v
                        lfnb = nb
                        break
                    if d == 2 and deg2v < 0:
                        deg2v = v
                        deg2nb = nb
                    m &= m - 1
                if lf < 0:
                    break
                cur += 1
                pc -= 2 if lfnb else 1
                p &= ~(adj[lf] | BIT[lf])
        if not p:
            if cur > best:
                best = cur
            return
        if cur + pc <= best:
            return
        # Greedy clique cover of the remaining vertices.
        classes = []
        uncolored = p
        while uncolored:
            cls = 0
            avail = uncolored
            while avail:
                lsb = avail & -avail
                cls |= lsb
                avail &= adj[lsb.bit_length() - 1]
            uncolored &= ~cls
            classes.append(cls)
        if cur + len(classes) <= best:
            return
        if deg2v >= 0 and len(classes) - (best - cur) >= 2:
            nb = deg2nb
            u = (nb & -nb).bit_length() - 1
            w = (nb ^ (nb & -nb)).bit_length() - 1
            if not (adj[u] >> w) & 1:
                expand(p & ~(nb | BIT[deg2v]), cur + 1)
                expand(p & ~(adj[u] | adj[w] | nb | BIT[deg2v]), cur + 2)
                return
        k = len(classes)
        for cls in reversed(classes):
            if cur + k <= best:
                return
            k -= 1
            while cls:
                lsb = cls & -cls
                expand(p & ~(adj[lsb.bit_length() - 1] | lsb), cur + 1)
                p &= ~lsb
                cls &= cls - 1
                pc -= 1
                if cur + pc <= best:
                    return

    expand(verts, 0)
    return best


def solve_graph(adj, n):
    # Isolated vertices belong to every maximum independent set.
    rest = 0
    iso = 0
    for v in range(n):
        if adj[v]:
            rest |= BIT[v]
        else:
            iso += 1
    avgdeg = sum(map(int.bit_count, adj)) / n
    alpha = iso
    # Split into connected components.
    while rest:
        lsb = rest & -rest
        comp = lsb
        frontier = lsb
        while frontier:
            nxt = 0
            m = frontier
            while m:
                nxt |= adj[(m & -m).bit_length() - 1]
                m &= m - 1
            frontier = nxt & rest & ~comp
            comp |= frontier
        rest &= ~comp
        alpha += alpha_component(adj, comp, avgdeg)
    return n - alpha


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        pos += 2
        adj = [0] * n
        it = iter(nums[pos:pos + 2 * m])
        pos += 2 * m
        for u, v in zip(it, it):
            adj[u] |= BIT[v]
            adj[v] |= BIT[u]
        answers.append(str(solve_graph(adj, n)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
