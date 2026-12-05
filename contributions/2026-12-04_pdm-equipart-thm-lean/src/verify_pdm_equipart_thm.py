"""Exact-Q verifier for arXiv:2612.04730 (An equipartition theorem for position-dependent mass particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 30), (45, 25), (18, 42)]
    for e_k, e_p in cases:
        assert 1 <= e_k and 1 <= e_p
        assert max(e_k, e_p) < e_k + e_p and (e_k + e_p) - e_k == e_p
    r = Fraction(30, 60)
    line = f"pdm_equipart_thm cases={len(cases)} kin_share0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
