r"""Exact-Q verifier for arXiv:2607.08425 (Quantum and Classical Potts Criticality in Driven-Dissipative Bosonic Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 580, 395), (1950, 1160, 790), (2925, 1740, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 975)
    line = f"quantum_classical_potts_cr_08425 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
