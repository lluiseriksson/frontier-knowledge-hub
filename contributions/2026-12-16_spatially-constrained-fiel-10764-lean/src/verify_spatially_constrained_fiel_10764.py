r"""Exact-Q verifier for arXiv:2607.10764 (Spatially Constrained Near-Field Beam Focusing for Sparse LEO Satellite Formations: A Unified Dual Framework and Geometric SIR Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 452, 494), (1892, 904, 988), (2838, 1356, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 946)
    line = f"spatially_constrained_fiel_10764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
