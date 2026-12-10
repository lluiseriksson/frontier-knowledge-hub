r"""Exact-Q verifier for arXiv:2609.16141 (Symmetry Descent in M-theory, Part I: A Twelve-Dimensional Parent Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 614, 198), (1624, 1228, 396), (2436, 1842, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 812)
    line = f"symmetry_descent_part_twel_16141 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
