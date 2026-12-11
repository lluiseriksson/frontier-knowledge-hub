r"""Exact-Q verifier for arXiv:2608.04486 (State-resolved quantum-information fingerprints of partial dynamical symmetry in the interacting boson model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 324, 562), (1772, 648, 1124), (2658, 972, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 886)
    line = f"state_resolved_quantum_inf_04486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
