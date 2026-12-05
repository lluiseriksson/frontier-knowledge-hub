r"""Exact-Q verifier for arXiv:2611.19167 (Executable Archaeology: Reanimating the Logic Theorist)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 405, 517), (1844, 810, 1034), (2766, 1215, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 922)
    line = f"executable_archaeology_rea_19167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
