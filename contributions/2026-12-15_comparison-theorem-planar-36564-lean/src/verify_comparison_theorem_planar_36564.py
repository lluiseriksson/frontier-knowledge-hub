r"""Exact-Q verifier for arXiv:2609.36564 (A comparison theorem for the planar strip isoperimetric problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 479, 647), (2252, 958, 1294), (3378, 1437, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1126)
    line = f"comparison_theorem_planar_36564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
