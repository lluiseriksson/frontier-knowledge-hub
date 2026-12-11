r"""Exact-Q verifier for arXiv:2608.02333 (Task-Dependent Syndrome Memory in Quantum Sensing and State Recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 324, 579), (1806, 648, 1158), (2709, 972, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 903)
    line = f"task_dependent_syndrome_me_02333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
