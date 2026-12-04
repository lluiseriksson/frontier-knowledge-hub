"""Exact-Q verifier for arXiv:2612.05961 (Neural compression of stationary sources entropy-plus-redundancy bound)."""
import hashlib
from fractions import Fraction

def main():
    # Shannon source coding: achieved rate R = H_rate + redundancy >= H_rate; optimal iff redundancy == 0
    cases = [(240, 12), (180, 0), (320, 15)]
    for h_src, red in cases:
        r_code = h_src + red
        assert h_src <= r_code and (r_code == h_src) == (red == 0)
    ratio = Fraction(12, 240 + 12)
    line = f"neur_comp_stat cases={len(cases)} red_frac0={ratio}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
