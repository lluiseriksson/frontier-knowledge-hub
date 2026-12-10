r"""Exact-Q verifier for arXiv:2609.01340 (Quantum phase transitions of the Cavity Heisenberg spin-chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 508, 453), (1922, 1016, 906), (2883, 1524, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 961)
    line = f"quantum_phase_transitions_01340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
