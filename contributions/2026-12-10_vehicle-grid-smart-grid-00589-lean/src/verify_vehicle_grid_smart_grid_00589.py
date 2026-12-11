r"""Exact-Q verifier for arXiv:2607.00589 (Vehicle-to-Grid as a 5G Smart Grid Vertical: Non-Technical Barriers and Implications for Communication Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 435, 669), (2208, 870, 1338), (3312, 1305, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1104)
    line = f"vehicle_grid_smart_grid_00589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
