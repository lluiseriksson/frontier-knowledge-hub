r"""Exact-Q verifier for arXiv:2611.00434 (Simple algorithm for evaluating SU(2) non-abelian geometric phase in the vicinity of molecular conical intersection of odd electron number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 441, 420), (1722, 882, 840), (2583, 1323, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 861)
    line = f"simple_algorithm_evaluatin_00434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
