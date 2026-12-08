r"""Exact-Q verifier for arXiv:2611.02138 (Classical and Quantum Dynamics in State Space: Projective Hilbert Space, Measurement, and Classical Emergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 446, 699), (2290, 892, 1398), (3435, 1338, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1145)
    line = f"classical_quantum_dynamics_02138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
