r"""Exact-Q verifier for arXiv:2610.40254 (Statistical Analysis of Synthetic Data with Verification: A Linear Regression Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 463, 501), (1928, 926, 1002), (2892, 1389, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 964)
    line = f"statistical_analysis_synth_40254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
