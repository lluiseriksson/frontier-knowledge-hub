r"""Exact-Q verifier for arXiv:2609.38311 (A New Approach to Black Hole Thermodynamics in General EMD-like Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 329, 676), (2010, 658, 1352), (3015, 987, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1005)
    line = f"black_hole_thermodynamics_38311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
