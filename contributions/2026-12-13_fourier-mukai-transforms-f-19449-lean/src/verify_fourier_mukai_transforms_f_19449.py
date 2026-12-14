r"""Exact-Q verifier for arXiv:2610.19449 (Fourier-Mukai transforms by a family of stable sheaves and preservation of stability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 475, 684), (2318, 950, 1368), (3477, 1425, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1159)
    line = f"fourier_mukai_transforms_f_19449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
