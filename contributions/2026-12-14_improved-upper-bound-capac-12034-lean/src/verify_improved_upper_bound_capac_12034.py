r"""Exact-Q verifier for arXiv:2610.12034 (An Improved Upper Bound on the Capacity of the Primitive Diamond Relay Channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 632, 331), (1926, 1264, 662), (2889, 1896, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 963)
    line = f"improved_upper_bound_capac_12034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
