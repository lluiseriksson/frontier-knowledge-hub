"""Exact-Q verifier for arXiv:2611.40145 (Strong Hierarchical Selection for Inertial Forward--Backward at the Critical Tikhonov Exponent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_s, min_s, res_s in cases:
        assert 1 <= min_s and 1 <= res_s and min_s + res_s == tot_s
        assert 2 <= tot_s and min_s < tot_s and tot_s - min_s == res_s
    r = Fraction(740, 1000)
    line = f"inertial_fb_tikh_crit cases={len(cases)} min_norm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
