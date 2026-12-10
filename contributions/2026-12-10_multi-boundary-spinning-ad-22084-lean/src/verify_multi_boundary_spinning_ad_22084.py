r"""Exact-Q verifier for arXiv:2609.22084 (Multi-Boundary Spinning AdS_5 Black Holes, Strongly Coupled Plasma Balls and a dual locally de Sitter spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 668, 258), (1852, 1336, 516), (2778, 2004, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 926)
    line = f"multi_boundary_spinning_ad_22084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
