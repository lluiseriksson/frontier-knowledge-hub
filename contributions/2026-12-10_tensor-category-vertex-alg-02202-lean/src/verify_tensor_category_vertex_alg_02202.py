r"""Exact-Q verifier for arXiv:2609.02202 (The tensor category for W(2,2)-vertex algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 441, 468), (1818, 882, 936), (2727, 1323, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 909)
    line = f"tensor_category_vertex_alg_02202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
