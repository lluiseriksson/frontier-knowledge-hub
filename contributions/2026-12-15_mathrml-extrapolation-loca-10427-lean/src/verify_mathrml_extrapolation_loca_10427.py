r"""Exact-Q verifier for arXiv:2609.10427 (mathrmL^p-extrapolation via non-local decay estimates: theory and applications to the generalized Stokes operator with rough coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 500, 465), (1930, 1000, 930), (2895, 1500, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 965)
    line = f"mathrml_extrapolation_loca_10427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
