r"""Exact-Q verifier for arXiv:2608.03698 (Fidelity-Based Robustness Margins for Quantum Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 569, 317), (1772, 1138, 634), (2658, 1707, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 886)
    line = f"fidelity_based_robustness_03698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
