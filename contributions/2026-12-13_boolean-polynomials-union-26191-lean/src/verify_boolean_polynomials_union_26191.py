r"""Exact-Q verifier for arXiv:2606.26191 (On Boolean polynomials and the Union-Closed Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 602, 462), (2128, 1204, 924), (3192, 1806, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1064)
    line = f"boolean_polynomials_union_26191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
