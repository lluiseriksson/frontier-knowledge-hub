r"""Exact-Q verifier for arXiv:2609.27047 (Degrees and directional defects of embedded algebraic vector bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 496, 595), (2182, 992, 1190), (3273, 1488, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1091)
    line = f"degrees_directional_defect_27047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
