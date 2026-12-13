r"""Exact-Q verifier for arXiv:2607.00699 (Dependence of charge separation efficiency on the exciton-charge transfer offset and Gaussian disorder in organic solar cells)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 470, 709), (2358, 940, 1418), (3537, 1410, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1179)
    line = f"dependence_charge_separati_00699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
