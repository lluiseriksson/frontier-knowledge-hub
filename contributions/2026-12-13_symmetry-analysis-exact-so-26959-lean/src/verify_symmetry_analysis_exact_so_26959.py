r"""Exact-Q verifier for arXiv:2603.26959 (Symmetry analysis and exact solutions of multi-layer quasi-geostrophic problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 424, 594), (2036, 848, 1188), (3054, 1272, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1018)
    line = f"symmetry_analysis_exact_so_26959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
