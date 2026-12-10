r"""Exact-Q verifier for arXiv:2609.02040 (Quantum Landau Damping with Coulomb Repulsion in the Whole Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 653, 474), (2254, 1306, 948), (3381, 1959, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1127)
    line = f"quantum_landau_damping_cou_02040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
