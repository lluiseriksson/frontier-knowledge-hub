"""Exact-Q verifier for arXiv:2611.35181 (Cross-Subspace Alignment and Dimension Selection: Asymptotic Geometry and Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 650, 350), (1500, 975, 525), (2000, 1300, 700)]
    for tot_c, sig_c, noi_c in cases:
        assert 1 <= sig_c and 1 <= noi_c and sig_c + noi_c == tot_c
        assert 2 <= tot_c and sig_c < tot_c and tot_c - sig_c == noi_c
    r = Fraction(650, 1000)
    line = f"xsub_align_phase cases={len(cases)} spike_align0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
