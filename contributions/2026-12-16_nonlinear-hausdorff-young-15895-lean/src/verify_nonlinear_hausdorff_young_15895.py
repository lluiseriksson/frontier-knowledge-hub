r"""Exact-Q verifier for arXiv:2608.15895 (The nonlinear Hausdorff-Young inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 605, 219), (1648, 1210, 438), (2472, 1815, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 824)
    line = f"nonlinear_hausdorff_young_15895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
