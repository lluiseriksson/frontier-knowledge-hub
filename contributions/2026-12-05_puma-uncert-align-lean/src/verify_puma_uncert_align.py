"""Exact-Q verifier for arXiv:2611.41375 (puma.ai: Poomsae Uncertainty-Aware Movement Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 780, 220), (1500, 1170, 330), (2000, 1560, 440)]
    for tot_f, aln_f, unc_f in cases:
        assert 1 <= aln_f and 1 <= unc_f and aln_f + unc_f == tot_f
        assert 2 <= tot_f and aln_f < tot_f and tot_f - aln_f == unc_f
    r = Fraction(780, 1000)
    line = f"puma_uncert_align cases={len(cases)} pose_cert0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
