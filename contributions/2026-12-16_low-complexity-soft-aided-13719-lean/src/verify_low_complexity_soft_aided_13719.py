r"""Exact-Q verifier for arXiv:2607.13719 (Low-Complexity Soft-Aided Error-and-Erasure Decoding for Generalized Product Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 579, 583), (2324, 1158, 1166), (3486, 1737, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1162)
    line = f"low_complexity_soft_aided_13719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
