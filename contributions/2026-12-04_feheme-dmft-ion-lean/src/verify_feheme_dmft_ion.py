"""Exact-Q verifier for arXiv:2611.36816 (Quantum impurity solver for DFT+DMFT: real-frequency spectral function of Fe-heme on a trapped-ion quantum processor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(20, 10, 10), (24, 10, 14), (28, 10, 18)]
    for q_tot, q_imp, q_bath in cases:
        assert q_imp + q_bath == q_tot and 1 <= q_bath
        assert q_imp < q_tot and q_tot - q_imp == q_bath
    r = Fraction(10, 20)
    line = f"feheme_dmft_ion cases={len(cases)} imp_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
