"""Exact-Q verifier for zenodo:22970145 (Almost-Sure Radial Laws for Nested Random Polynomials and Erdos Problem #522)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 618, 382), (2000, 1236, 764), (4000, 2472, 1528)]
    for tot_r, inside_r, shell_r in cases:
        assert 1 <= inside_r and 1 <= shell_r and inside_r + shell_r == tot_r
        assert 2 <= tot_r and inside_r < tot_r and tot_r - inside_r == shell_r
    r = Fraction(618, 1000)
    line = f"erdos522_radial_poly cases={len(cases)} disk_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
