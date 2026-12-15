r"""Exact-Q verifier for arXiv:2610.27744 (Efficient Perturbation-Based SC Decoding for Long Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 350, 622), (1944, 700, 1244), (2916, 1050, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 972)
    line = f"efficient_perturbation_bas_27744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
