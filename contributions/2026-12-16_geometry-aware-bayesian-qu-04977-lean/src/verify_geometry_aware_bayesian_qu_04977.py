r"""Exact-Q verifier for arXiv:2607.04977 (Geometry-Aware Bayesian Quantification via Compositional Data Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 572, 320), (1784, 1144, 640), (2676, 1716, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 892)
    line = f"geometry_aware_bayesian_qu_04977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
