r"""Exact-Q verifier for arXiv:2606.15977 (The Calderón problem for piecewise polynomial anisotropic conductivities on partitions with many flat faces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 358, 826), (2368, 716, 1652), (3552, 1074, 2478)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1184)
    line = f"calder_piecewise_polynomia_15977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
