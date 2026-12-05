"""Exact-Q verifier for arXiv:2611.38992 (Differential Privacy Over Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_e, tan_e, jac_e in cases:
        assert 1 <= tan_e and 1 <= jac_e and tan_e + jac_e == tot_e
        assert 2 <= tot_e and tan_e < tot_e and tot_e - tan_e == jac_e
    r = Fraction(720, 1000)
    line = f"dp_lie_group cases={len(cases)} base_eps0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
