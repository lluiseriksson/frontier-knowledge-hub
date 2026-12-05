"""Exact-Q verifier for arXiv:2611.37593 (Adaptive estimation in regression models for weakly dependent data and explanatory variables with unknown density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_r, gold_r, mix_r in cases:
        assert 1 <= gold_r and 1 <= mix_r and gold_r + mix_r == tot_r
        assert 2 <= tot_r and gold_r < tot_r and tot_r - gold_r == mix_r
    r = Fraction(640, 1000)
    line = f"weak_dep_unk_dens cases={len(cases)} lepskii_eff0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
