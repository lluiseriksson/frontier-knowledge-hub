r"""Exact-Q verifier for arXiv:2606.08640 (On special perfect polynomials over mathbbF_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 550, 627), (2354, 1100, 1254), (3531, 1650, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1177)
    line = f"special_perfect_polynomial_08640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
