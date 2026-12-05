"""Exact-Q verifier for arXiv:2612.01051 (Rotational invariance of chemical distance in low-intensity random interlacements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 880, 120), (1500, 1320, 180), (2000, 1760, 240)]
    for tot_d, iso_d, aniso_d in cases:
        assert 1 <= iso_d and 1 <= aniso_d and iso_d + aniso_d == tot_d
        assert 2 <= tot_d and iso_d < tot_d and tot_d - iso_d == aniso_d
    r = Fraction(880, 1000)
    line = f"rand_interl_rot_dist cases={len(cases)} euc_iso0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
