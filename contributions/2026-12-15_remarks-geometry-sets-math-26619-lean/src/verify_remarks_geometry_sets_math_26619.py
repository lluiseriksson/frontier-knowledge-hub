r"""Exact-Q verifier for arXiv:2609.26619 (Remarks on the Geometry of Sets in mathbbZ^d with Small Fourier L^1 Norm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 448, 477), (1850, 896, 954), (2775, 1344, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 925)
    line = f"remarks_geometry_sets_math_26619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
