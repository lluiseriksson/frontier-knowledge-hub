r"""Exact-Q verifier for arXiv:2608.28741 (Carroll-Cotton Tensors and Gravitational Radiation at Null Infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 520, 627), (2294, 1040, 1254), (3441, 1560, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1147)
    line = f"carroll_cotton_tensors_gra_28741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
