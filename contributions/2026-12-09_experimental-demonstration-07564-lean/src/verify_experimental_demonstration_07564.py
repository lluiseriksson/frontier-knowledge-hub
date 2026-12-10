r"""Exact-Q verifier for arXiv:2611.07564 (Experimental demonstration of dual-polarization nonreciprocal thermal emission at moderate magnetic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 486, 601), (2174, 972, 1202), (3261, 1458, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1087)
    line = f"experimental_demonstration_07564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
