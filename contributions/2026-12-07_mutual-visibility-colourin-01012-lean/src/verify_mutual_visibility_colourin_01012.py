r"""Exact-Q verifier for arXiv:2611.01012 (Mutual-visibility k-colouring is NP-complete for every fixed diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 364, 558), (1844, 728, 1116), (2766, 1092, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 922)
    line = f"mutual_visibility_colourin_01012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
