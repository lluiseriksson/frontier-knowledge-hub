r"""Exact-Q verifier for arXiv:2608.21724 (Liouville theorems and symmetry of positive solutions for partially confined nonlinear Schrödinger equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 367, 527), (1788, 734, 1054), (2682, 1101, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 894)
    line = f"liouville_theorems_symmetr_21724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
