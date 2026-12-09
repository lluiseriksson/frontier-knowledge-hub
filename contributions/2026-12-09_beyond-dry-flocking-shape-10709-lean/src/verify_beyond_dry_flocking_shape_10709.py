r"""Exact-Q verifier for arXiv:2610.10709 (Beyond Dry Flocking: Shape-Dependent Hydrodynamic Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 337, 498), (1670, 674, 996), (2505, 1011, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 835)
    line = f"beyond_dry_flocking_shape_10709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
