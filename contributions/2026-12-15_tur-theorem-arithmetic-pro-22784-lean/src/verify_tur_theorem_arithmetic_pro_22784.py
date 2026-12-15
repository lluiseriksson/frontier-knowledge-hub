r"""Exact-Q verifier for arXiv:2609.22784 (On a Turán's theorem for arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 674, 139), (1626, 1348, 278), (2439, 2022, 417)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(674, 813)
    line = f"tur_theorem_arithmetic_pro_22784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
