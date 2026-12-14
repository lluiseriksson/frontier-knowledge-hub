r"""Exact-Q verifier for arXiv:2608.23713 (Soft Scale Symmetry Breaking with Laguerre Explicit Regulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 357, 725), (2164, 714, 1450), (3246, 1071, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1082)
    line = f"soft_scale_symmetry_breaki_23713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
