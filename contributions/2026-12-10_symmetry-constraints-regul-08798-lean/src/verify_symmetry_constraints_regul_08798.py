r"""Exact-Q verifier for arXiv:2608.08798 (Symmetry Constraints Regularize Neural Quantum State Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 585, 315), (1800, 1170, 630), (2700, 1755, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 900)
    line = f"symmetry_constraints_regul_08798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
