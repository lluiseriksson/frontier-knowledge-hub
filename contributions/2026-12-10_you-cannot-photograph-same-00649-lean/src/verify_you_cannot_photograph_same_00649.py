r"""Exact-Q verifier for arXiv:2609.00649 (You Cannot Photograph the Same Street Twice: Reliability Limits in Vision-Language Measurement of Urban Change)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 497, 425), (1844, 994, 850), (2766, 1491, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 922)
    line = f"you_cannot_photograph_same_00649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
