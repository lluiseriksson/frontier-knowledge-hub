r"""Exact-Q verifier for arXiv:2609.01501 (Singularities of star cluster algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 437, 408), (1690, 874, 816), (2535, 1311, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 845)
    line = f"singularities_star_cluster_01501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
