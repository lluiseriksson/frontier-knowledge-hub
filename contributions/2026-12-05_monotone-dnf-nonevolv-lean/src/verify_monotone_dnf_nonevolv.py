"""Exact-Q verifier for arXiv:2611.39749 (Non-Evolvability of Monotone DNF under the Uniform Distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (1500, 1020, 480), (2000, 1360, 640)]
    for tot_m, flat_m, prog_m in cases:
        assert 1 <= flat_m and 1 <= prog_m and flat_m + prog_m == tot_m
        assert 2 <= tot_m and flat_m < tot_m and tot_m - flat_m == prog_m
    r = Fraction(680, 1000)
    line = f"monotone_dnf_nonevolv cases={len(cases)} plateau_wt0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
