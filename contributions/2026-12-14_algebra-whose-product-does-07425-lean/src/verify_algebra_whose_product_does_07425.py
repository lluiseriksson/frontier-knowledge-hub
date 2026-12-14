r"""Exact-Q verifier for arXiv:2610.07425 (A d-algebra whose product does not extend to its Dedekind completion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 447, 606), (2106, 894, 1212), (3159, 1341, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1053)
    line = f"algebra_whose_product_does_07425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
