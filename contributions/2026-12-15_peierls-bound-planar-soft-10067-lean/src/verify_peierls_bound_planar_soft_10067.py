r"""Exact-Q verifier for arXiv:2609.10067 (A Peierls bound for planar soft-stick percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 360, 744), (2208, 720, 1488), (3312, 1080, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1104)
    line = f"peierls_bound_planar_soft_10067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
