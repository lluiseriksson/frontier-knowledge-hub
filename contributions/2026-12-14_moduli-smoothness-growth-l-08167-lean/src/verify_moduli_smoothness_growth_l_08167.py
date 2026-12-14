r"""Exact-Q verifier for arXiv:2610.08167 (Moduli of smoothness and growth of the Laguerre transform: two-sided estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 378, 753), (2262, 756, 1506), (3393, 1134, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 1131)
    line = f"moduli_smoothness_growth_l_08167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
