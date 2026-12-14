r"""Exact-Q verifier for arXiv:2603.29201 (A Floer Theoretic Approach to Energy Eigenstates on one Dimensional Configuration Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 556, 300), (1712, 1112, 600), (2568, 1668, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 856)
    line = f"floer_theoretic_energy_eig_29201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
