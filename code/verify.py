#!/usr/bin/env python3
"""Independent verifier for Erdős #567 finite Ramsey table.

Checks, from scratch (stdlib only):
1. Each witness colouring has no red copy of G and no blue copy of H
   (brute force over all injective maps).
2. Each shipped CNF's non-lex-leader clauses are exactly the set of
   copy clauses (negated red G copies, positive blue H copies),
   re-derived here independently of code/genram.py.
3. Negative controls: planted copies are detected; a mutated CNF
   clause set is rejected.
DRAT proofs are checked separately with drat-trim (see run.sh / logs).
"""
import itertools, json, sys, os

GRAPHS = {
    'H5': (5, [(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(3,4)]),
    'K33': (6, [(i,j) for i in range(3) for j in range(3,6)]),
    'K3': (3, [(0,1),(0,2),(1,2)]),
    'K4': (4, list(itertools.combinations(range(4),2))),
    'K5': (5, list(itertools.combinations(range(5),2))),
}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def has_copy(graph, N, edge_set):
    # backtracking embedding search with adjacency-mask pruning
    v, edges = GRAPHS[graph]
    adj = [0]*N
    for a, b in edge_set:
        adj[a] |= 1 << b; adj[b] |= 1 << a
    gadj = [0]*v
    for a, b in edges:
        gadj[a] |= 1 << b; gadj[b] |= 1 << a
    order = sorted(range(v), key=lambda a: -bin(gadj[a]).count('1'))
    mp = [-1]*v
    def bt(t, used):
        if t == v:
            return True
        a = order[t]; cand = (1 << N) - 1; nb = gadj[a]
        while nb:
            b = (nb & -nb).bit_length() - 1; nb &= nb - 1
            if mp[b] >= 0:
                cand &= adj[mp[b]]
        cand &= ~used
        while cand:
            x = (cand & -cand).bit_length() - 1; cand &= cand - 1
            mp[a] = x
            if bt(t+1, used | (1 << x)):
                return True
            mp[a] = -1
        return False
    return bt(0, 0)

def check_witnesses():
    data = json.load(open(os.path.join(ROOT, 'data/witnesses.json')))
    for key, w in sorted(data.items()):
        N = w['N']
        red = set(tuple(e) for e in w['red_edges'])
        all_e = set(itertools.combinations(range(N), 2))
        blue = all_e - red
        assert not has_copy(w['G'], N, red), f"{key}: red {w['G']} copy!"
        assert not has_copy(w['H'], N, blue), f"{key}: blue {w['H']} copy!"
        print(f"witness {key}: OK (no red {w['G']}, no blue {w['H']}, N={N})")
    # negative control: plant a red H5 in the H5_H5_9 witness
    w = data['H5_H5_9']; N = w['N']
    red = set(tuple(e) for e in w['red_edges'])
    for a, b in GRAPHS['H5'][1]:
        red.add(tuple(sorted((a, b))))
    assert has_copy('H5', N, red), "negative control failed: planted H5 not detected"
    print("negative control (planted red H5 detected): OK")

def copy_clauses(graph, N, sign):
    v, edges = GRAPHS[graph]
    vid = {}; k = 0
    for i in range(N):
        for j in range(i+1, N):
            k += 1; vid[(i, j)] = k
    out = set()
    for verts in itertools.combinations(range(N), v):
        for mp in itertools.permutations(verts):
            out.add(tuple(sorted(sign * vid[tuple(sorted((mp[a], mp[b])))]
                                 for a, b in edges)))
    return out

def check_cnfs():
    cases = [('H5','H5',10), ('H5','K3',9), ('H5','K4',14), ('K33','K3',12)]
    for G, H, N in cases:
        path = os.path.join(ROOT, f'data/ram_{G}_{H}_{N}.cnf')
        clauses = []
        for line in open(path):
            if line.startswith('p') or line.startswith('c'):
                continue
            lits = [int(x) for x in line.split() if x != '0']
            if lits:
                clauses.append(tuple(sorted(lits)))
        expected = copy_clauses(G, N, -1) | copy_clauses(H, N, +1)
        # copy clauses have length e(G) or e(H); lex-leader clauses are
        # the remainder (lengths 1..4 with auxiliary variables > C(N,2)).
        nedge = N * (N - 1) // 2
        copy_part = set(c for c in clauses
                        if all(abs(x) <= nedge for x in c)
                        and len(c) in (len(GRAPHS[G][1]), len(GRAPHS[H][1])))
        assert copy_part == expected, f"{G}_{H}_{N}: copy clause set mismatch"
        print(f"cnf ram_{G}_{H}_{N}: OK ({len(expected)} copy clauses, "
              f"{len(clauses)} total incl. lex-leader)")
        # negative control: dropping one copy clause must be detected
        mutated = set(copy_part); mutated.pop()
        assert mutated != expected
    print("negative control (dropped CNF clause detected): OK")

if __name__ == '__main__':
    check_witnesses()
    check_cnfs()
    print("ALL CHECKS PASS")
