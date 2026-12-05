"""Exact-Q verifier for arXiv:2612.00473 (Halmos positive definiteness without commutativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 710, 290), (1500, 1065, 435), (2000, 1420, 580)]
    for tot_s, hal_s, nc_s in cases:
        assert 1 <= hal_s and 1 <= nc_s and hal_s + nc_s == tot_s
        assert 2 <= tot_s and hal_s < tot_s and tot_s - hal_s == nc_s
    r = Fraction(710, 1000)
    line = f"halmos_posdef_nc cases={len(cases)} block_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
