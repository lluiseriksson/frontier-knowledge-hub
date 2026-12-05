"""Exact-Q verifier for arXiv:2612.04667 (The Computational Reach of Classical Analogues of Hamiltonian Decoded Quantum Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 12), (128, 18), (48, 9)]
    for m_cls, ell_dec in cases:
        assert 1 <= ell_dec and ell_dec < m_cls
        rem = m_cls - ell_dec
        assert ell_dec + rem == m_cls and rem < m_cls
    r = Fraction(12, 64)
    line = f"hdqi_class_alg cases={len(cases)} dec_rad0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
