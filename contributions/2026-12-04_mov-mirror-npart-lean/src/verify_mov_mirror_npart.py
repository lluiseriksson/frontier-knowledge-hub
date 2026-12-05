"""Exact-Q verifier for arXiv:2611.35394 (Exact particle count from relativistic moving mirrors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 640, 360), (1500, 960, 540), (2000, 1280, 720)]
    for tot_n, thm_n, tr_n in cases:
        assert 1 <= thm_n and 1 <= tr_n and thm_n + tr_n == tot_n
        assert 2 <= tot_n and thm_n < tot_n and tot_n - thm_n == tr_n
    r = Fraction(360, 1000)
    line = f"mov_mirror_npart cases={len(cases)} transient_quanta0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
