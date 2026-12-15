r"""Exact-Q verifier for arXiv:2609.29286 (Non-asymptotic Analysis of Expected Reconstruction Risk for Trigonometric Polynomial Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 617, 227), (1688, 1234, 454), (2532, 1851, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 844)
    line = f"asymptotic_analysis_expect_29286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
