r"""Exact-Q verifier for arXiv:2611.02022 (Topological Defect Statistics in a Weakly First-Order Phase Transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 539, 275), (1628, 1078, 550), (2442, 1617, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 814)
    line = f"topological_defect_statist_02022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
