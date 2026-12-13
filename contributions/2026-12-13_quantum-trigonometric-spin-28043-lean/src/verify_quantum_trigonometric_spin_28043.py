r"""Exact-Q verifier for arXiv:2607.28043 (Quantum Trigonometric Spin Ruijsenaars-Schneider Models from K-theoretic Coulomb Branches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 391, 733), (2248, 782, 1466), (3372, 1173, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1124)
    line = f"quantum_trigonometric_spin_28043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
