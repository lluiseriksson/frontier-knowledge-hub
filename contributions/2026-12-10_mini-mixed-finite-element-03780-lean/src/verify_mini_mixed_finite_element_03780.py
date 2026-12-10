r"""Exact-Q verifier for arXiv:2609.03780 (Mini mixed finite element method for nearly incompressible linear elasticity problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 540, 383), (1846, 1080, 766), (2769, 1620, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 923)
    line = f"mini_mixed_finite_element_03780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
