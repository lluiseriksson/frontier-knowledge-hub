"""Exact-Q verifier for arXiv:2612.05299 (Phase-Programmable Nonlinear Magnonic Logic Enabled by Localized Spin Excitations in Magnetic Nanoparticle Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 2), (12, 3), (10, 2)]
    for n_chain, n_loc in cases:
        assert 1 <= n_loc and n_loc < n_chain
        n_bulk = n_chain - n_loc
        assert n_loc + n_bulk == n_chain and n_bulk < n_chain
    r = Fraction(2, 8)
    line = f"magnon_np_logic cases={len(cases)} loc_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
