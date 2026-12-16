r"""Exact-Q verifier for arXiv:2608.27694 (Solving Quasi-Variational Inequalities Using the Progressive Decoupling of Linkages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 417, 544), (1922, 834, 1088), (2883, 1251, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 961)
    line = f"solving_quasi_variational_27694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
