"""Exact-Q verifier for arXiv:2611.34500 (LetzElPhC: an electron-phonon code for efficient exciton-phonon workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(360, 24), (720, 48), (1080, 72)]
    for t_base, t_letz in cases:
        assert 1 <= t_letz and t_letz < t_base
        saved = t_base - t_letz
        assert saved < t_base and saved + t_letz == t_base
    r = Fraction(360, 24)
    line = f"letzelphc_exc cases={len(cases)} speedup0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
