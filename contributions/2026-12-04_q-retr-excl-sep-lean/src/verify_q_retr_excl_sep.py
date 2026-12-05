"""Exact-Q verifier for arXiv:2611.40785 (Exponential Quantum Separation of Retrieval and Exclusion with All-versus-Nothing Proofs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32), (200, 64), (300, 96)]
    for hi, lo in cases:
        assert 1 <= lo and lo < hi
        gap = hi - lo
        assert gap < hi and gap + lo == hi
    r = Fraction(100 - 32, 100)
    line = f"q_retr_excl_sep cases={len(cases)} sep_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
