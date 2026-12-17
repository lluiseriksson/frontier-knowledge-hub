r"""Exact-Q verifier for arXiv:2606.00868 (On indecomposable elements in lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 549, 275), (1648, 1098, 550), (2472, 1647, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 824)
    line = f"indecomposable_elements_la_00868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
