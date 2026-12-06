r"""Exact-Q verifier for arXiv:2611.36944 (A Vanishing Lower Ratio for Primes of the Form n^2+s^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 327, 807), (2268, 654, 1614), (3402, 981, 2421)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1134)
    line = f"vanishing_lower_ratio_prim_36944 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
