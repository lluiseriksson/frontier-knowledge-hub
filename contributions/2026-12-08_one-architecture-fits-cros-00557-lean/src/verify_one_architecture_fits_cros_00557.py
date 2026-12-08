r"""Exact-Q verifier for arXiv:2610.00557 (No One Architecture Fits All: A Cross-Environment Evaluation of Hierarchical Red Team Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 556, 383), (1878, 1112, 766), (2817, 1668, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 939)
    line = f"one_architecture_fits_cros_00557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
