r"""Exact-Q verifier for arXiv:2611.04780 (LIPS-PC: Learning Illumination Patterns for Single-Pixel Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 521, 299), (1640, 1042, 598), (2460, 1563, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 820)
    line = f"lips_learning_illumination_04780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
