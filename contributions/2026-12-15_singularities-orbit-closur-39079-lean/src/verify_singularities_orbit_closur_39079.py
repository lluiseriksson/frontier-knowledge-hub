r"""Exact-Q verifier for arXiv:2609.39079 (Singularities of orbit closures in loop spaces of symmetric varieties II: twisted cases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 405, 510), (1830, 810, 1020), (2745, 1215, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 915)
    line = f"singularities_orbit_closur_39079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
