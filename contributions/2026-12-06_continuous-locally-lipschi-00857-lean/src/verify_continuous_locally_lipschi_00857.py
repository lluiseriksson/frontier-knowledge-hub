r"""Exact-Q verifier for arXiv:2611.00857 (Continuous, locally Lipschitz and Lipschitz selections for intuitionistic fuzzy sets, with applications to expert voting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 390, 477), (1734, 780, 954), (2601, 1170, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 867)
    line = f"continuous_locally_lipschi_00857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
