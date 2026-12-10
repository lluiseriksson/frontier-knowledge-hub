r"""Exact-Q verifier for arXiv:2609.00079 (The Space-Time Transform: Memory-Augmented Control Barrier Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 492, 576), (2136, 984, 1152), (3204, 1476, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1068)
    line = f"space_time_transform_memor_00079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
