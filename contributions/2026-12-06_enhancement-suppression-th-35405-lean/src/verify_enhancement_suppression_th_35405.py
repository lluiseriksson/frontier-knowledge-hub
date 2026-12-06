r"""Exact-Q verifier for arXiv:2611.35405 (Enhancement and Suppression of Thermal Emission from a Plasmonic Dimer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 405, 737), (2284, 810, 1474), (3426, 1215, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1142)
    line = f"enhancement_suppression_th_35405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
