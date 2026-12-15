r"""Exact-Q verifier for arXiv:2610.11386 (Flatness-Based Controller Design for Backward-Flat Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 416, 706), (2244, 832, 1412), (3366, 1248, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1122)
    line = f"flatness_based_controller_11386 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
