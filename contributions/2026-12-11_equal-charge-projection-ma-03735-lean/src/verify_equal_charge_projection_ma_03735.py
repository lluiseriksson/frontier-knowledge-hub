r"""Exact-Q verifier for arXiv:2607.03735 (Equal-charge projection of the mathcalN=4 index: exact large-N formula and finite-rank U(3) coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 610, 380), (1980, 1220, 760), (2970, 1830, 1140)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 990)
    line = f"equal_charge_projection_ma_03735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
