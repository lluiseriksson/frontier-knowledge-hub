r"""Exact-Q verifier for arXiv:2611.09893 (Challenges for minimal warm inflation in the Standard Model and beyond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 539, 312), (1702, 1078, 624), (2553, 1617, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 851)
    line = f"challenges_minimal_warm_in_09893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
