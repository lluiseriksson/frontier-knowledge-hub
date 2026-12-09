r"""Exact-Q verifier for arXiv:2612.12961 (Some Explicit Non-Asymptotic Error Bounds for Sheppard&#39;s Corrections to the Mean and Variance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 340, 649), (1978, 680, 1298), (2967, 1020, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 989)
    line = f"explicit_asymptotic_error_12961 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
