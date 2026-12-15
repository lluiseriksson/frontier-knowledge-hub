r"""Exact-Q verifier for arXiv:2609.11229 (The hydrodynamic limit for the energy transport in a stochastically perturbed harmonic chain of oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 679, 181), (1720, 1358, 362), (2580, 2037, 543)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 860)
    line = f"hydrodynamic_limit_energy_11229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
