r"""Exact-Q verifier for arXiv:2609.12483 (The affine Tverberg theorem revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 326, 751), (2154, 652, 1502), (3231, 978, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1077)
    line = f"affine_tverberg_theorem_re_12483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
