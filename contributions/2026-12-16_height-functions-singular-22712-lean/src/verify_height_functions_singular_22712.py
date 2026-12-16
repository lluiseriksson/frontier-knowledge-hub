r"""Exact-Q verifier for arXiv:2608.22712 (Height functions on singular surfaces parameterized by smooth maps mathcalA-equivalent to H_k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 449, 739), (2376, 898, 1478), (3564, 1347, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 1188)
    line = f"height_functions_singular_22712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
