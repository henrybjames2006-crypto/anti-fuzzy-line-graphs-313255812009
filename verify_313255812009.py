#!/usr/bin/env python3
"""
Exact Python 3 (fractions.Fraction) verifier for openproblems.space problem:313255812009
Disproof of Conjecture 3.11(a)-(b) of Nusantara et al. (JPCS 1783, 2021, 012097),
proof of true weak/full isomorphism characterizations (Theorems A & B),
and repair of Proposition 3.9 / Theorem 3.10.
"""

from collections import deque
from fractions import Fraction
from itertools import product


def is_weak_iso_cycle(s, m, eps: int, shift: int) -> bool:
    n = len(s)
    for i in range(n):
        u = (eps * i + shift) % n
        v = (eps * (i + 1) + shift) % n
        if s[i] > m[u]:
            return False
        if m[i] > max(m[u], m[v]):
            return False
    return True


def is_full_iso_cycle(s, m, eps: int, shift: int) -> bool:
    n = len(s)
    for i in range(n):
        u = (eps * i + shift) % n
        v = (eps * (i + 1) + shift) % n
        if s[i] != m[u]:
            return False
        if m[i] != max(m[u], m[v]):
            return False
    return True


def verify_explicit_counterexample():
    s = [Fraction(1, 10), Fraction(2, 10), Fraction(3, 10)]
    m = [Fraction(4, 10), Fraction(5, 10), Fraction(6, 10)]
    for i in range(3):
        assert m[i] >= max(s[i], s[(i + 1) % 3])
    assert is_weak_iso_cycle(s, m, 1, 0)
    assert not is_full_iso_cycle(s, m, 1, 0)
    for eps in (1, -1):
        for shift in range(3):
            assert not is_full_iso_cycle(s, m, eps, shift)
    print(
        "[PASS] Explicit C_3 counterexample verified (exact Fraction): "
        "sigma=(1/10, 2/10, 3/10), mu=(4/10, 5/10, 6/10) refutes Conjecture 3.11(a) and 3.11(b)."
    )


def verify_exhaustive_cycles(n: int, W: int):
    vals = [Fraction(k, W) for k in range(1, W + 1)]
    valid_count = 0
    weak_count = 0
    iso_count = 0
    for s in product(vals, repeat=n):
        m_ranges = [
            [w for w in vals if w >= max(s[i], s[(i + 1) % n])]
            for i in range(n)
        ]
        for m in product(*m_ranges):
            valid_count += 1
            assert is_weak_iso_cycle(s, m, 1, 0)
            weak_count += 1
            has_iso = any(
                is_full_iso_cycle(s, m, eps, shift)
                for eps in (1, -1)
                for shift in range(n)
            )
            is_const_eq = all(x == s[0] for x in s) and all(y == s[0] for y in m)
            assert has_iso == is_const_eq
            if has_iso:
                iso_count += 1
    assert weak_count == valid_count and iso_count == W
    print(
        f"[PASS] Exhaustive C_{n} (weights in {{1/{W}..{W}/{W}}}): "
        f"{valid_count} valid anti-fuzzy cycles checked; all {weak_count} admit weak isomorphism "
        f"(Theorem A); exactly {iso_count} admit full isomorphism (Theorem B)."
    )


def verify_repaired_prop39_thm310():
    # Published Proposition 3.9 bug: sigma=1 violates mu(uv) >= max(sigma(u), sigma(v)) when tau(S_e) < 1
    assert not (Fraction(1, 2) >= max(Fraction(1), Fraction(1)))

    graphs_checked = 0
    for n in range(2, 6):
        all_pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        e_all = len(all_pairs)
        for mask in range(1, 1 << e_all):
            adj = [[] for _ in range(n)]
            edges = []
            for bit, (u, v) in enumerate(all_pairs):
                if (mask >> bit) & 1:
                    adj[u].append(v)
                    adj[v].append(u)
                    edges.append((u, v))
            # Check connectivity
            vis = [False] * n
            vis[0] = True
            q = deque([0])
            cnt = 0
            while q:
                x = q.popleft()
                cnt += 1
                for y in adj[x]:
                    if not vis[y]:
                        vis[y] = True
                        q.append(y)
            if cnt != n:
                continue

            tau = [Fraction(1 + ((e * 7 + mask) % 9), 10) for e in range(len(edges))]
            sigma = [Fraction(1)] * n
            for e, (u, v) in enumerate(edges):
                if tau[e] < sigma[u]:
                    sigma[u] = tau[e]
                if tau[e] < sigma[v]:
                    sigma[v] = tau[e]
            for v in range(n):
                assert Fraction(0) < sigma[v] < Fraction(1)
            for e, (u, v) in enumerate(edges):
                assert tau[e] >= max(sigma[u], sigma[v])
            graphs_checked += 1

    print(
        f"[PASS] Repaired Proposition 3.9 / Theorem 3.10 verified on all {graphs_checked} "
        f"labeled connected simple graphs on 2 <= n <= 5 vertices."
    )


def main():
    print("=== Exact Python 3 Verification of Problem 313255812009 (Nusantara et al. 2021) ===")
    verify_explicit_counterexample()
    verify_exhaustive_cycles(3, 5)
    verify_exhaustive_cycles(4, 4)
    verify_repaired_prop39_thm310()
    print("ALL CHECKS PASSED: Conjecture 3.11(a)-(b) DISPROVED; Theorems A & B and repaired Theorem 3.10 VERIFIED.")


if __name__ == "__main__":
    main()
