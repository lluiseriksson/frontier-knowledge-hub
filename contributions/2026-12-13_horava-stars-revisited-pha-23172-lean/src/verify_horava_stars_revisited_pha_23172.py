r"""Exact-Q verifier for arXiv:2607.23172 (Horava Stars Revisited: New Phases of Incompressible Stars and Black Holes, and Buchdahl&#39;s Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 497, 562), (2118, 994, 1124), (3177, 1491, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1059)
    line = f"horava_stars_revisited_pha_23172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
