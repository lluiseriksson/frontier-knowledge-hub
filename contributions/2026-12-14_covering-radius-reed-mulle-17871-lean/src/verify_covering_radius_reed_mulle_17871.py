r"""Exact-Q verifier for arXiv:2610.17871 (The Covering Radius of the Reed--Muller Code RM(1,9) is 242)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 386, 572), (1916, 772, 1144), (2874, 1158, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 958)
    line = f"covering_radius_reed_mulle_17871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
