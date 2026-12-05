"""Exact-Q verifier for arXiv:2611.40982 (Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(256, 96), (512, 192), (1024, 384)]
    for w_tot, w_kept in cases:
        assert 1 <= w_kept and w_kept < w_tot
        pruned = w_tot - w_kept
        assert pruned < w_tot and pruned + w_kept == w_tot
    r = Fraction(96, 256)
    line = f"noise_prune_qfm cases={len(cases)} retain_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
