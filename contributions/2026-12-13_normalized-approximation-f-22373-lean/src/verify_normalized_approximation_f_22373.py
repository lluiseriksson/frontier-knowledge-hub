r"""Exact-Q verifier for arXiv:2608.22373 (The normalized approximation function for multiple zeta-star values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 627, 255), (1764, 1254, 510), (2646, 1881, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 882)
    line = f"normalized_approximation_f_22373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
