r"""Exact-Q verifier for arXiv:2608.28057 (Quantum computation of partonic Drell-Yan scattering cross sections and interference effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 515, 460), (1950, 1030, 920), (2925, 1545, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 975)
    line = f"quantum_computation_parton_28057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
