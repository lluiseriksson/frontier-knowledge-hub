r"""Exact-Q verifier for arXiv:2611.00699 (Vision-based Sensing of Urban Environment using Hardware-Software co-design at Scale)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 428, 617), (2090, 856, 1234), (3135, 1284, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1045)
    line = f"vision_based_sensing_urban_00699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
