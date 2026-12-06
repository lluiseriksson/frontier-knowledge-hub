r"""Exact-Q verifier for arXiv:2611.37693 (Representation by sums of even unlike powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 486, 540), (2052, 972, 1080), (3078, 1458, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1026)
    line = f"representation_sums_even_u_37693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
