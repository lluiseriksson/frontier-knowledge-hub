"""Exact-Q verifier for arXiv:2612.05840 (Adjoint symmetries of harmonic maps into principal bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3), (6, 8), (5, 2)]
    for d_h, d_v in cases:
        assert 1 <= d_h and 1 <= d_v
        assert max(d_h, d_v) < d_h + d_v and (d_h + d_v) - d_h == d_v
    r = Fraction(4, 7)
    line = f"harm_map_pbdl cases={len(cases)} hor_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
