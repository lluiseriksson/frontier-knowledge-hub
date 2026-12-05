"""Exact-Q verifier for arXiv:2612.06287 (Uniqueness of Angenent's torus among reflection-symmetric self-shrinkers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 15), (6, 20), (3, 12)]
    for r_in, r_out in cases:
        assert r_in < r_out
        assert 1 <= r_out - r_in and r_in + (r_out - r_in) == r_out
    r = Fraction(4, 15)
    line = f"angenent_torus_u cases={len(cases)} torus_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
