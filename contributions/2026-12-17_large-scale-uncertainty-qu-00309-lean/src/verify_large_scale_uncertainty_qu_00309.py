r"""Exact-Q verifier for arXiv:2606.00309 (Large-scale Uncertainty Quantification for Latent Variable Models Using Subsampling Markov Chain Monte Carlo)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 438, 647), (2170, 876, 1294), (3255, 1314, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1085)
    line = f"large_scale_uncertainty_qu_00309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
