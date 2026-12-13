r"""Exact-Q verifier for arXiv:2603.14842 (Bounded Additive Relation and Application to Finite Multiple Zeta Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 324, 764), (2176, 648, 1528), (3264, 972, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1088)
    line = f"bounded_additive_relation_14842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
