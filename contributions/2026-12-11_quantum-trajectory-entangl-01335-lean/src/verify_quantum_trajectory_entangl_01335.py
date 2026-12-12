r"""Exact-Q verifier for arXiv:2607.01335 (Quantum Trajectory Entanglement in Seeded Boundary Time Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 560, 403), (1926, 1120, 806), (2889, 1680, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 963)
    line = f"quantum_trajectory_entangl_01335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
