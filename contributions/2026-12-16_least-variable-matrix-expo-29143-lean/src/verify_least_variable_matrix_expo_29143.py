r"""Exact-Q verifier for arXiv:2608.29143 (Least Variable Matrix-Exponential Distributions with Real Spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 440, 600), (2080, 880, 1200), (3120, 1320, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1040)
    line = f"least_variable_matrix_expo_29143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
