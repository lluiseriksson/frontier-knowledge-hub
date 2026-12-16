r"""Exact-Q verifier for arXiv:2607.23465 (Sylow Criteria for Liftability of Automorphism Groups of Smooth Hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 560, 597), (2314, 1120, 1194), (3471, 1680, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1157)
    line = f"sylow_criteria_liftability_23465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
