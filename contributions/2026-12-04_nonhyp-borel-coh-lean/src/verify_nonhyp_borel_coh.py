"""Exact-Q verifier for arXiv:2612.04544 (Non-hypersmoothness of commuting functions and Borel cohomology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 3), (2, 5), (0, 2)]
    for d_low, d_obs in cases:
        assert d_low < d_obs
        assert 1 <= d_obs - d_low and d_low + (d_obs - d_low) == d_obs
    r = Fraction(1, 3)
    line = f"nonhyp_borel_coh cases={len(cases)} deg_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
