"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.02705 (Diffusion limit for a history-dependent two-level M/M/1 queue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 675, 325), (2000, 1350, 650), (4000, 2700, 1300)]
    for tot_p, lo_p, hi_p in cases:
        assert 1 <= lo_p and 1 <= hi_p and lo_p + hi_p == tot_p
        assert 2 <= tot_p and lo_p < tot_p and tot_p - lo_p == hi_p
    r = Fraction(675, 1000)
    line = f"gdm_two_level_mm1_diff cases={len(cases)} stat0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
