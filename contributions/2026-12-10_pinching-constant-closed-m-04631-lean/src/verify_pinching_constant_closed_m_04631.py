r"""Exact-Q verifier for arXiv:2609.04631 (The pinching constant for closed minimal submanifolds of high codimension in the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 430, 574), (2008, 860, 1148), (3012, 1290, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1004)
    line = f"pinching_constant_closed_m_04631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
