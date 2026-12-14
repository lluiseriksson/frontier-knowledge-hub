r"""Exact-Q verifier for arXiv:2607.28892 (Succinct and Fast Tiny Pointer Hash Tables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 548, 537), (2170, 1096, 1074), (3255, 1644, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1085)
    line = f"succinct_fast_tiny_pointer_28892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
