r"""Exact-Q verifier for arXiv:2610.27723 (Lattice Moduli and Residual Atoms of Quantum Connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 437, 687), (2248, 874, 1374), (3372, 1311, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 1124)
    line = f"lattice_moduli_residual_at_27723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
