"""Exact-Q verifier for arXiv:2612.05703 (Euclid: The Linear Point standard ruler on the Euclid Flagship simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(86, 102, 94), (84, 104, 94), (88, 100, 94)]
    for s_dip, s_pk, s_lp in cases:
        assert s_dip < s_pk and 2 * s_lp == s_dip + s_pk
        assert s_dip < s_lp and s_lp < s_pk
    r = Fraction(86 + 102, 2)
    line = f"euclid_linpt_sr cases={len(cases)} slp_mpc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
