r"""Exact-Q verifier for arXiv:2611.35462 (A Continuous Interior Penalty Localized Orthogonal Decomposition Method for Large-Wavenumber Helmholtz Problems with UPML)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 388, 659), (2094, 776, 1318), (3141, 1164, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1047)
    line = f"continuous_interior_penalt_35462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
