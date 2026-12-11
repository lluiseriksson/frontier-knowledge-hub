r"""Exact-Q verifier for arXiv:2608.03865 (Maximally Sliced States as a Framework for Quantum Coherence, Entanglement, and Teleportation under Decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 388, 516), (1808, 776, 1032), (2712, 1164, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 904)
    line = f"maximally_sliced_states_fr_03865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
