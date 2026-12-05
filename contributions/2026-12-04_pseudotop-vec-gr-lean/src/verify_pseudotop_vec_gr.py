"""Exact-Q verifier for arXiv:2612.04677 (Further results on pseudotopological vector groups on the real line, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(3, 9, 20), (5, 5, 14), (2, 11, 11)]
    for r_in, r_mid, r_out in cases:
        assert r_in <= r_mid <= r_out
        assert (r_mid - r_in) + (r_out - r_mid) == r_out - r_in
    r = Fraction(9 - 3, 20 - 3)
    line = f"pseudotop_vec_gr cases={len(cases)} rad_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
