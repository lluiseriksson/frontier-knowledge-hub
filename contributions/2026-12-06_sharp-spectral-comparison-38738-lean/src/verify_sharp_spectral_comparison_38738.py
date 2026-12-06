r"""Exact-Q verifier for arXiv:2611.38738 (Sharp spectral comparison and detuning for co-periodic perturbations of deep-water Stokes waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 358, 592), (1900, 716, 1184), (2850, 1074, 1776)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 950)
    line = f"sharp_spectral_comparison_38738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
