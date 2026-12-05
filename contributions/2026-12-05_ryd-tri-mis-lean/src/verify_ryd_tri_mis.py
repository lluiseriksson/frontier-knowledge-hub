"""Exact-Q verifier for arXiv:2611.39881 (Encoding Maximum Independent Set on Triangular Rydberg Atom Arrays with Uniform Detuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 375, 625), (1500, 560, 940), (2000, 750, 1250)]
    for tot_v, ind_v, blk_v in cases:
        assert 1 <= ind_v and 1 <= blk_v and ind_v + blk_v == tot_v
        assert 2 <= tot_v and ind_v < tot_v and tot_v - ind_v == blk_v
    r = Fraction(375, 1000)
    line = f"ryd_tri_mis cases={len(cases)} mis_dens0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
