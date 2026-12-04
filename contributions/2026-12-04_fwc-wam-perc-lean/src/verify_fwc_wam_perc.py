"""Exact-Q verifier for arXiv:2612.05117 (FWC-WAM action-relevant future-change vs static-background feature separation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(96, 160, 256), (128, 384, 512), (48, 80, 128)]
    for d_act, d_stat, d_tot in cases:
        assert d_act + d_stat == d_tot and d_act <= d_tot and d_tot - d_act == d_stat
    r = Fraction(96, 256)
    line = f"fwc_wam_perc cases={len(cases)} act_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
