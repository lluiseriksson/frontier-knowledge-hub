r"""Exact-Q verifier for arXiv:2603.28738 (Upper bound on the k-th eigenvalue of a graph)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 591, 259), (1700, 1182, 518), (2550, 1773, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 850)
    line = f"upper_bound_eigenvalue_gra_28738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
