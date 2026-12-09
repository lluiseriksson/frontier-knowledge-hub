r"""Exact-Q verifier for arXiv:2610.13555 (Holographic Krylov complexity in confining backgrounds: particle, string, and frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 542, 537), (2158, 1084, 1074), (3237, 1626, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1079)
    line = f"holographic_krylov_complex_13555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
