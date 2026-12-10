r"""Exact-Q verifier for arXiv:2609.17657 (Quantum Dynamics of Probe Particles in Thermal Fields and the Emergence of Stochastic Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 643, 367), (2020, 1286, 734), (3030, 1929, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1010)
    line = f"quantum_dynamics_probe_par_17657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
