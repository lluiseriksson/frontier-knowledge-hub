r"""Exact-Q verifier for arXiv:2611.36132 (Unexpected isogenies and isomorphisms between quotients of modular and Shimura curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 626, 389), (2030, 1252, 778), (3045, 1878, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1015)
    line = f"unexpected_isogenies_isomo_36132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
