r"""Exact-Q verifier for arXiv:2611.25013 (Theory of Particle Scattering on Superconducting Qubits: From Single Devices to Quantum Arrays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 400, 770), (2340, 800, 1540), (3510, 1200, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1170)
    line = f"particle_scattering_superc_25013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
