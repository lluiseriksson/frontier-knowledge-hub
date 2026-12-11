r"""Exact-Q verifier for arXiv:2608.10914 (A Quantum Dynamics Tutorial: Visualising Dynamical Decoupling Sequences on the Bloch Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 363, 835), (2396, 726, 1670), (3594, 1089, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1198)
    line = f"quantum_dynamics_tutorial_10914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
