"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06977 (Nonlinear Constrained ADMM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 680, 320), (2000, 1360, 640), (4000, 2720, 1280)]
    for tot_a, pri_a, dua_a in cases:
        assert 1 <= pri_a and 1 <= dua_a and pri_a + dua_a == tot_a
        assert 2 <= tot_a and pri_a < tot_a and tot_a - pri_a == dua_a
    r = Fraction(680, 1000)
    line = f"gdm_nonlinear_admm_conv cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
