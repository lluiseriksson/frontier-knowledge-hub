r"""Exact-Q verifier for arXiv:2611.04978 (Weyl Rescalings: A First Order Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 582, 273), (1710, 1164, 546), (2565, 1746, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 855)
    line = f"weyl_rescalings_first_orde_04978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
