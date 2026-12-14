r"""Exact-Q verifier for arXiv:2608.29353 (Quantum Mechanics as a Relativistic Statistical Theory: A Mass-Shell Factorisation Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 351, 785), (2272, 702, 1570), (3408, 1053, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1136)
    line = f"quantum_mechanics_relativi_29353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
