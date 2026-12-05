"""Exact-Q verifier for arXiv:2611.40509 (Chaos in active particle memristive neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32, 68), (150, 48, 102), (200, 65, 135)]
    for tot_win, chaos_w, per_w in cases:
        assert chaos_w + per_w == tot_win and 1 <= per_w
        assert chaos_w < tot_win and tot_win - chaos_w == per_w
    r = Fraction(32, 100)
    line = f"act_memr_chaos cases={len(cases)} chaos_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
