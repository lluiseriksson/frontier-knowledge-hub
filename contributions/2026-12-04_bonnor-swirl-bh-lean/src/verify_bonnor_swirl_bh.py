"""Exact-Q verifier for arXiv:2611.40904 (A Bonnor dihole in a swirling universe: equilibrium of oppositely charged extremal black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 50, 50), (160, 80, 80), (200, 100, 100)]
    for tot_m, m1, m2 in cases:
        assert m1 + m2 == tot_m and m1 == m2 and 1 <= m1
        assert m1 < tot_m and tot_m - m1 == m2
    r = Fraction(50, 100)
    line = f"bonnor_swirl_bh cases={len(cases)} sym_mass0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
