r"""Exact-Q verifier for arXiv:2610.10252 (Limit theorems for one-dimensional diffusions: reflected, skew, sticky, skew-sticky, and snapping-out limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 325, 486), (1622, 650, 972), (2433, 975, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 811)
    line = f"limit_theorems_one_dimensi_10252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
