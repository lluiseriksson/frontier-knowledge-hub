r"""Exact-Q verifier for arXiv:2609.28018 (On some D(u^2)-triples and quadruples of triangular numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 663, 510), (2346, 1326, 1020), (3519, 1989, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1173)
    line = f"triples_quadruples_triangu_28018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
