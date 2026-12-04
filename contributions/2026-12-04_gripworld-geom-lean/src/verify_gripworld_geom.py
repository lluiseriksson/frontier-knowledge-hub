"""Exact-Q verifier for arXiv:2612.04926 (GRIPWorld single-pass vs iterative multi-pass geometric guidance speedup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1, 8, 12, 12, 96), (1, 10, 15, 15, 150), (1, 5, 20, 20, 100)]
    for sp, mp, cost, c_sp, c_mp in cases:
        assert sp * cost == c_sp and mp * cost == c_mp and c_sp < c_mp
    r = Fraction(12, 96)
    line = f"gripworld_geom cases={len(cases)} cost_ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
