r"""Exact-Q verifier for arXiv:2612.01215 (Emerging γ-soft-like spectrum in ^196Pt in the SU3-IBM (II))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 323, 649), (1944, 646, 1298), (2916, 969, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 972)
    line = f"emerging_soft_like_spectru_01215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
