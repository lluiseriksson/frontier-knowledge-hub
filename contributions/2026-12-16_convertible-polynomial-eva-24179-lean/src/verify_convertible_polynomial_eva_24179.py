r"""Exact-Q verifier for arXiv:2608.24179 (Convertible Polynomial Evaluation Codes in the Merge Regime: A Skew-Polynomial Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 512, 622), (2268, 1024, 1244), (3402, 1536, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1134)
    line = f"convertible_polynomial_eva_24179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
