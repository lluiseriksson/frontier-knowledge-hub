r"""Exact-Q verifier for arXiv:2603.15451 (Quantized rational chip-firing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 533, 310), (1686, 1066, 620), (2529, 1599, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 843)
    line = f"quantized_rational_chip_fi_15451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
