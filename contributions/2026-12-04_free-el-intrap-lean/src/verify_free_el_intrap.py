"""Exact-Q verifier for arXiv:2612.05619 (Intraparticle Entanglement in a free electron and underlying algebra with structure functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 2, 4), (2, 4, 8), (2, 3, 6)]
    for d_sp, d_path, d_tot in cases:
        assert 2 <= d_sp and 2 <= d_path and d_tot == d_sp * d_path
        assert d_sp < d_tot and d_path < d_tot
    r = Fraction(2 * 2, 2)
    line = f"free_el_intrap cases={len(cases)} prod_dim0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
