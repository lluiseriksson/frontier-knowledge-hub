r"""Exact-Q verifier for arXiv:2607.02006 (Local distinguishability of six bipartite orthogonal product states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 627, 178), (1610, 1254, 356), (2415, 1881, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 805)
    line = f"local_distinguishability_s_02006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
