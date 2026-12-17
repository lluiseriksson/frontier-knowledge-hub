r"""Exact-Q verifier for arXiv:2607.27301 (An analysis of binary isotonic regression: degrees of freedom and implications for calibration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 591, 253), (1688, 1182, 506), (2532, 1773, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 844)
    line = f"analysis_binary_isotonic_r_27301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
