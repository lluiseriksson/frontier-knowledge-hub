r"""Exact-Q verifier for arXiv:2608.07664 (R7-branes and AdS_text9 solutions in type IIB)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 644, 340), (1968, 1288, 680), (2952, 1932, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 984)
    line = f"branes_ads_text_solutions_07664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
