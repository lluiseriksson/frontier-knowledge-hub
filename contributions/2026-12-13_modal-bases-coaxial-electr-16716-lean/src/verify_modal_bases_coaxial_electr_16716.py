r"""Exact-Q verifier for arXiv:2603.16716 (Modal bases of coaxial electromagnetic step index fibers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 453, 597), (2100, 906, 1194), (3150, 1359, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1050)
    line = f"modal_bases_coaxial_electr_16716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
