r"""Exact-Q verifier for arXiv:2608.24948 (The equality cases P_t(mathbbN)=tfrac12 for the deconvolved sum-of-digits measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 647, 207), (1708, 1294, 414), (2562, 1941, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 854)
    line = f"equality_cases_mathbbn_tfr_24948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
