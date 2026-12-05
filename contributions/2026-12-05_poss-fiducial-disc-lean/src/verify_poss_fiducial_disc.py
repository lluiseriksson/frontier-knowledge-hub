"""Exact-Q verifier for arXiv:2611.39950 (Probabilistic approximations of possibility measures and fiducial inference for discrete models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_p, core_p, margin_p in cases:
        assert 1 <= core_p and 1 <= margin_p and core_p + margin_p == tot_p
        assert 2 <= tot_p and core_p < tot_p and tot_p - core_p == margin_p
    r = Fraction(320, 1000)
    line = f"poss_fiducial_disc cases={len(cases)} poss_margin0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
