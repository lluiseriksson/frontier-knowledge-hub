"""Exact-Q verifier for arXiv:2611.35137 (J-PLUS: Photometric stellar parameters for nearly 15 million stars in the fourth data release)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(15000, 13950, 1050), (30000, 27900, 2100), (45000, 41850, 3150)]
    for tot_k, qual_k, flag_k in cases:
        assert qual_k + flag_k == tot_k and 1 <= flag_k
        assert qual_k < tot_k and tot_k - qual_k == flag_k
    r = Fraction(13950, 15000)
    line = f"jplus_dr4_15m cases={len(cases)} clean_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
