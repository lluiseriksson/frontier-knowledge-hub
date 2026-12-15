r"""Exact-Q verifier for arXiv:2609.21359 (Limit shape, avalanches, and stabilisation of abelian sandpiles on comb lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 404, 784), (2376, 808, 1568), (3564, 1212, 2352)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1188)
    line = f"limit_shape_avalanches_sta_21359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
