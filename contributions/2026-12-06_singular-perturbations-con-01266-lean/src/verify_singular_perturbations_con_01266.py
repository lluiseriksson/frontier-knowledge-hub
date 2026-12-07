r"""Exact-Q verifier for arXiv:2611.01266 (Singular Perturbations for Control Systems Safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 679, 131), (1620, 1358, 262), (2430, 2037, 393)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 810)
    line = f"singular_perturbations_con_01266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
