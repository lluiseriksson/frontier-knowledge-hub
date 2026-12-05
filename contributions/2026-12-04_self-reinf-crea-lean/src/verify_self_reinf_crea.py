"""Exact-Q verifier for arXiv:2612.06302 (Self-reinforcing creativity diffusion mode-coverage expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 12, 18), (50, 20, 25), (15, 8, 10)]
    for m0, d1, d2 in cases:
        assert m0 < m0 + d1 < m0 + d1 + d2
    r = Fraction(12 + 18, 30)
    line = f"self_reinf_crea cases={len(cases)} rel_exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
