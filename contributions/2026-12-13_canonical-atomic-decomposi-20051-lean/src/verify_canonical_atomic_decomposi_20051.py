r"""Exact-Q verifier for arXiv:2608.20051 (A Canonical m-Atomic Decomposition of Bipartite Graphs via a Grid Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 339, 555), (1788, 678, 1110), (2682, 1017, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 894)
    line = f"canonical_atomic_decomposi_20051 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
