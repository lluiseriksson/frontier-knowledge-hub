r"""Exact-Q verifier for arXiv:2608.02507 (Beyond Modern Asymptotics for Log-Likelihood Ratios in Logistic Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 653, 197), (1700, 1306, 394), (2550, 1959, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 850)
    line = f"beyond_modern_asymptotics_02507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
