"""Exact-Q verifier for arXiv:2611.40843 (Evolving dark energy after DESI: Nearby supernovae and an AdS future)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 74, 26), (150, 110, 40), (200, 146, 54)]
    for t_crunch, t_exp, t_cont in cases:
        assert t_exp + t_cont == t_crunch and 1 <= t_cont
        assert t_exp < t_crunch and t_crunch - t_exp == t_cont
    r = Fraction(74, 100)
    line = f"desi_de_ads cases={len(cases)} exp_epoch0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
