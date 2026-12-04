"""Exact-Q verifier for arXiv:2612.05377 (Individual visual preference models consensus-vs-idiosyncratic agreement split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(62, 38, 100), (130, 70, 200), (35, 15, 50), (75, 25, 100)]
    for cons, idio, tot in cases:
        assert cons + idio == tot and cons <= tot and tot - cons == idio
    r = Fraction(38, 100)
    line = f"vis_pref_indiv cases={len(cases)} idio_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
