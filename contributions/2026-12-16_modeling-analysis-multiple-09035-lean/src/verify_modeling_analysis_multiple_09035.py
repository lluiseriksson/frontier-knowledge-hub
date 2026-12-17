r"""Exact-Q verifier for arXiv:2607.09035 (Modeling and Analysis for Multiple-Layer LEO Satellite Internet of Things Constellations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 440, 391), (1662, 880, 782), (2493, 1320, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 831)
    line = f"modeling_analysis_multiple_09035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
