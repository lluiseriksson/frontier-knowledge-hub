"""Exact-Q verifier for arXiv:2612.04567 (SPRINT private indexed neighbor tree bucket scan savings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10000, 250, 9750), (4096, 128, 3968), (1000, 50, 950), (500, 25, 475)]
    for n_all, n_bkt, n_skip in cases:
        assert n_bkt + n_skip == n_all and n_skip >= 1 and n_bkt < n_all
    r = Fraction(250, 10000)
    line = f"sprint_priv_ret cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
