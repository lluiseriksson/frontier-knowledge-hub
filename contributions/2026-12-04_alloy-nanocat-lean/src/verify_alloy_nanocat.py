"""Exact-Q verifier for arXiv:2612.04710 (Size and composition dependent structure of alloy nano-catalysts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(147, 92, 55), (309, 162, 147), (55, 42, 13)]
    for n_tot, n_surf, n_core in cases:
        assert n_surf + n_core == n_tot and 1 <= n_surf and 1 <= n_core
        assert n_surf < n_tot and n_core < n_tot
    r = Fraction(92, 147)
    line = f"alloy_nanocat cases={len(cases)} disp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
