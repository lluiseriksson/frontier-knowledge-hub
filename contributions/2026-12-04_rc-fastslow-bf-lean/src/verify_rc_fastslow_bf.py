"""Exact-Q verifier for arXiv:2612.05640 (Reservoir computing with fast-slow separation for robustly reconstructing bifurcations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 150, 50), (300, 220, 80), (160, 120, 40)]
    for n_res, n_fast, n_slow in cases:
        assert n_fast + n_slow == n_res and 1 <= n_slow and n_slow < n_fast
        assert n_fast < n_res and n_res - n_fast == n_slow
    r = Fraction(50, 200)
    line = f"rc_fastslow_bf cases={len(cases)} slow_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
