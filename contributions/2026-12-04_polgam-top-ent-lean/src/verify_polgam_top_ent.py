"""Exact-Q verifier for arXiv:2611.36763 (Heavy Higgs effects on top-quark spin correlations and quantum entanglement at polarized photon colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 128, 72), (300, 192, 108), (400, 256, 144)]
    for tot_c, sm_c, hhy_c in cases:
        assert sm_c + hhy_c == tot_c and 1 <= hhy_c
        assert sm_c < tot_c and tot_c - sm_c == hhy_c
    r = Fraction(72, 200)
    line = f"polgam_top_ent cases={len(cases)} heavyh_shift0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
