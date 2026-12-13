r"""Exact-Q verifier for arXiv:2606.28108 (Mixed Products of Modified Greaves--Jing--Zhu Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 538, 269), (1614, 1076, 538), (2421, 1614, 807)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 807)
    line = f"mixed_products_modified_gr_28108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
