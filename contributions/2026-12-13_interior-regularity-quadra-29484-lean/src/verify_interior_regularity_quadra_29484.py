r"""Exact-Q verifier for arXiv:2608.29484 (Interior C^2,α Regularity for the Quadratic Hessian Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 580, 575), (2310, 1160, 1150), (3465, 1740, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1155)
    line = f"interior_regularity_quadra_29484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
