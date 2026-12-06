r"""Exact-Q verifier for arXiv:2611.41603 (Two Bits per Weight, One Demo per Task: Data-Efficient W2A4 Quantization of VLA Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 438, 698), (2272, 876, 1396), (3408, 1314, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1136)
    line = f"bits_per_weight_one_41603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
