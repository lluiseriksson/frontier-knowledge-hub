#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.01244 (On-board hyperspectral compression & downlink)."""
import hashlib
from fractions import Fraction

def main() -> None:
    # 20 Gbps sensor for 600s obs = 12000 Gb; downlink 2 Gbps for 1200s = 2400 Gb -> min CR = 5
    r_raw, t_obs = Fraction(20, 1), Fraction(600, 1)
    r_dl, t_dl = Fraction(2, 1), Fraction(1200, 1)
    min_cr = (r_raw * t_obs) / (r_dl * t_dl)
    assert min_cr == Fraction(5, 1)
    for cr in [Fraction(5, 1), Fraction(6, 1), Fraction(8, 1)]:
        assert r_raw * t_obs / cr <= r_dl * t_dl
    lines = [f"raw_Gb={r_raw * t_obs} dl_cap_Gb={r_dl * t_dl} min_CR={min_cr}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
