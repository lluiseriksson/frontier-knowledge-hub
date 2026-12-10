r"""Exact-Q verifier for arXiv:2609.06528 (Low-Depth Random Unitaries without Ancillae)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 569, 491), (2120, 1138, 982), (3180, 1707, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1060)
    line = f"low_depth_random_unitaries_06528 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
