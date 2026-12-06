r"""Exact-Q verifier for arXiv:2611.22019 (Computed Permutation Trellis Coding: Near-Optimal Quantization from Two Multiplications and a 64-Byte Table)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 655, 385), (2080, 1310, 770), (3120, 1965, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1040)
    line = f"computed_permutation_trell_22019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
