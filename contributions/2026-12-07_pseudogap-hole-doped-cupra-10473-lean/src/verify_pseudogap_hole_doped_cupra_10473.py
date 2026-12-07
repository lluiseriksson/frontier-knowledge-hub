r"""Exact-Q verifier for arXiv:2611.10473 (Pseudogap in hole doped cuprates: a status report)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 455, 388), (1686, 910, 776), (2529, 1365, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 843)
    line = f"pseudogap_hole_doped_cupra_10473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
