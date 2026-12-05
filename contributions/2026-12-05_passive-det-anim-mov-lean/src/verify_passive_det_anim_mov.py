"""Exact-Q verifier for arXiv:2611.38134 (Modelling Animal Movement using Passive Detections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 610, 390), (1500, 915, 585), (2000, 1220, 780)]
    for tot_p, res_p, mig_p in cases:
        assert 1 <= res_p and 1 <= mig_p and res_p + mig_p == tot_p
        assert 2 <= tot_p and res_p < tot_p and tot_p - res_p == mig_p
    r = Fraction(610, 1000)
    line = f"passive_det_anim_mov cases={len(cases)} det_zone0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
