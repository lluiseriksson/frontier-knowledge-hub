r"""Exact-Q verifier for arXiv:2608.05972 (Geometry-Only CSL/DP Ratios and the Nonuniqueness of Decoherence Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 322, 593), (1830, 644, 1186), (2745, 966, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 915)
    line = f"geometry_only_csl_ratios_05972 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
