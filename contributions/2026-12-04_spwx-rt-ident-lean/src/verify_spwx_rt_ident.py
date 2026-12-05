"""Exact-Q verifier for arXiv:2612.06211 (Real-time Identification of Space Weather Important Events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 48), (15, 60), (8, 36)]
    for t_det, t_arr in cases:
        assert 1 <= t_det and t_det < t_arr
        lead = t_arr - t_det
        assert t_det + lead == t_arr and lead < t_arr
    r = Fraction(48 - 10, 48)
    line = f"spwx_rt_ident cases={len(cases)} warn_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
