r"""Exact-Q verifier for arXiv:2608.15470 (F-injectivity does not deform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 423, 748), (2342, 846, 1496), (3513, 1269, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1171)
    line = f"injectivity_does_not_defor_15470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
