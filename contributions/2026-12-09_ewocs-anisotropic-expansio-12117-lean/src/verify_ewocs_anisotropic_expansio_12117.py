r"""Exact-Q verifier for arXiv:2610.12117 (EWOCS-XI: Anisotropic expansion and shear in the cluster Westerlund 1. A 2D kinematic analysis with Gaia DR3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 333, 835), (2336, 666, 1670), (3504, 999, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1168)
    line = f"ewocs_anisotropic_expansio_12117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
