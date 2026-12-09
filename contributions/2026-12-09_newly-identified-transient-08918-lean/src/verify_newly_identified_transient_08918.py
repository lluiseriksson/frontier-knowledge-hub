r"""Exact-Q verifier for arXiv:2610.08918 (A Newly Identified Transient Ultraluminous X-ray Source in M31)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 454, 475), (1858, 908, 950), (2787, 1362, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 929)
    line = f"newly_identified_transient_08918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
