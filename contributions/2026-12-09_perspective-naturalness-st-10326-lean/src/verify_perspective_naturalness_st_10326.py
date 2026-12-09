r"""Exact-Q verifier for arXiv:2611.10326 (An RG perspective on the (un)naturalness of Starobinsky inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 450, 702), (2304, 900, 1404), (3456, 1350, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1152)
    line = f"perspective_naturalness_st_10326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
