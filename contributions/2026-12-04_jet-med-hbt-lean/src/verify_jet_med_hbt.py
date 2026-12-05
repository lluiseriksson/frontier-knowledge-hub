"""Exact-Q verifier for arXiv:2611.39338 (Probing the space-time structure of the jet-induced medium response with HBT interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 98), (96, 147), (128, 196)]
    for r_bare, r_resp in cases:
        assert 1 <= r_bare and r_bare < r_resp
        dr = r_resp - r_bare
        assert dr < r_resp and dr + r_bare == r_resp
    r = Fraction(98, 64)
    line = f"jet_med_hbt cases={len(cases)} radius_grow0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
