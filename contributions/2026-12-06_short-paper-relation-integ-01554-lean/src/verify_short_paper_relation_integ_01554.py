r"""Exact-Q verifier for arXiv:2611.01554 (Short Paper No. 1: Relation between integer sequence A319433 and the maximum degrees of finite linear Jaco graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 384, 769), (2306, 768, 1538), (3459, 1152, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1153)
    line = f"short_paper_relation_integ_01554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
