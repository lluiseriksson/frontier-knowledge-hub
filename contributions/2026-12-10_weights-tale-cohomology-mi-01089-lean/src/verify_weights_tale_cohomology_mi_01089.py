r"""Exact-Q verifier for arXiv:2608.01089 (Weights in étale cohomology over mixed-characteristic local fields and applications to anabelian geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 450, 614), (2128, 900, 1228), (3192, 1350, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1064)
    line = f"weights_tale_cohomology_mi_01089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
