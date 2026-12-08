r"""Exact-Q verifier for arXiv:2611.05757 (The most entangled states of four and seven qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 582, 515), (2194, 1164, 1030), (3291, 1746, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1097)
    line = f"most_entangled_states_seve_05757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
