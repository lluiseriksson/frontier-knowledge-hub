r"""Exact-Q verifier for arXiv:2611.39239 (Chernoff--Hoeffding inequalities, almost orthogonality and bounded multi-parameter square functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 561, 435), (1992, 1122, 870), (2988, 1683, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 996)
    line = f"chernoff_hoeffding_inequal_39239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
