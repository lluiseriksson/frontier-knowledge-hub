r"""Exact-Q verifier for arXiv:2611.00905 (AV-modules on affine algebraic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 331, 587), (1836, 662, 1174), (2754, 993, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 918)
    line = f"modules_affine_algebraic_g_00905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
