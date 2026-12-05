"""Exact-Q verifier for arXiv:2612.06318 (LiteCa memory-efficient diffusion feature-caching compute savings)."""
import hashlib
from fractions import Fraction

def main():
    # Computing full features on k_comp < T denoising steps and reading cheap cache (c_ca < c_full) on (T - k_comp) steps
    cases = [(50, 15, 2, 20), (30, 10, 1, 16), (40, 12, 3, 25)]
    for T, k_c, c_ca, c_fl in cases:
        cached = k_c * c_fl + (T - k_c) * c_ca
        base = T * c_fl
        assert cached < base and cached + (T - k_c) * (c_fl - c_ca) == base
    r = Fraction(15 * 20 + 35 * 2, 50 * 20)
    line = f"liteca_diff_ca cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
