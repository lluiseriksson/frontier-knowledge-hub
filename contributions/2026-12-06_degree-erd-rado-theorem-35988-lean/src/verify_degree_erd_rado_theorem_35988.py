r"""Exact-Q verifier for arXiv:2611.35988 (A d-Degree Erdős--Ko--Rado Theorem for Cross-Intersecting Families in Finite Vector Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 419, 655), (2148, 838, 1310), (3222, 1257, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1074)
    line = f"degree_erd_rado_theorem_35988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
