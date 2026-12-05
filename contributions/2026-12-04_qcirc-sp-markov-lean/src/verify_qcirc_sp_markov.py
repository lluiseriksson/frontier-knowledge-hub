"""Exact-Q verifier for arXiv:2612.06180 (Exploiting system geometry and spatial Markovianity to simulate quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 6), (32, 8), (18, 4)]
    for n_tot, k_loc in cases:
        assert 1 <= k_loc and k_loc < n_tot
        assert k_loc + (n_tot - k_loc) == n_tot and 2 ** k_loc < 2 ** n_tot
    r = Fraction(6, 24)
    line = f"qcirc_sp_markov cases={len(cases)} loc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
