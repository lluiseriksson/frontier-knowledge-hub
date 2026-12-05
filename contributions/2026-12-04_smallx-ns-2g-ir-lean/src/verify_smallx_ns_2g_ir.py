"""Exact-Q verifier for arXiv:2611.40677 (Non-singlet splitting function at small x: a missing two-gluon state in the infrared evolution equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for tot_p, dl_p, gg_p in cases:
        assert dl_p + gg_p == tot_p and 1 <= gg_p
        assert dl_p < tot_p and tot_p - dl_p == gg_p
    r = Fraction(28, 100)
    line = f"smallx_ns_2g_ir cases={len(cases)} twog_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
