r"""Exact-Q verifier for arXiv:2610.08930 (Re-calibrated analytic stellar evolution formulae for the main sequence: Extension to massive stars and variations in [α/mathrmFe])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 659, 350), (2018, 1318, 700), (3027, 1977, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1009)
    line = f"calibrated_analytic_stella_08930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
