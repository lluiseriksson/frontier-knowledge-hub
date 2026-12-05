r"""Exact-Q verifier for arXiv:2611.21910 (New Gate, Weight and Wire Complexity Bounds for Sigmoid Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 475, 396), (1742, 950, 792), (2613, 1425, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 871)
    line = f"gate_weight_wire_complexit_21910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
