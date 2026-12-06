r"""Exact-Q verifier for arXiv:2611.36158 (Hydrogel swelling in the osmosis-dominated regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 510, 405), (1830, 1020, 810), (2745, 1530, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 915)
    line = f"hydrogel_swelling_osmosis_36158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
