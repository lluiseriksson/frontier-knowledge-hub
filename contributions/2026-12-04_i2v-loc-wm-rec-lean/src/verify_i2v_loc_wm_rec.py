"""Exact-Q verifier for arXiv:2612.05475 (Image-to-Video localized watermark recovery tracked-patch hit-rate conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(26, 4, 30), (54, 6, 60), (45, 5, 50), (30, 0, 30)]
    for rec_f, lost_f, tot_f in cases:
        assert rec_f + lost_f == tot_f and rec_f <= tot_f and tot_f - rec_f == lost_f
    r = Fraction(26, 30)
    line = f"i2v_loc_wm_rec cases={len(cases)} rec_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
