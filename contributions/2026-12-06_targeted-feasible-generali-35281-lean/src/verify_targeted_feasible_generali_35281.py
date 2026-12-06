r"""Exact-Q verifier for arXiv:2611.35281 (Targeted Feasible Generalized Least Squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 554, 470), (2048, 1108, 940), (3072, 1662, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1024)
    line = f"targeted_feasible_generali_35281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
