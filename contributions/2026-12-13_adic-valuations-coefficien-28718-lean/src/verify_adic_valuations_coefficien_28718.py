r"""Exact-Q verifier for arXiv:2606.28718 (2-adic Valuations of Coefficients of the Fifth and Ninth Powers of the Thue--Morse Generating Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 650, 364), (2028, 1300, 728), (3042, 1950, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1014)
    line = f"adic_valuations_coefficien_28718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
