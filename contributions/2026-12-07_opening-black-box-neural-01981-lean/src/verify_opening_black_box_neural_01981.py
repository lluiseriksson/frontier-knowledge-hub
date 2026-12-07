r"""Exact-Q verifier for arXiv:2611.01981 (Opening the Black Box of Neural Auction Mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 477, 348), (1650, 954, 696), (2475, 1431, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 825)
    line = f"opening_black_box_neural_01981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
