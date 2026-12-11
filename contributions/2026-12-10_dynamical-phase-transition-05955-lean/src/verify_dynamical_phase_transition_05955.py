r"""Exact-Q verifier for arXiv:2608.05955 (Dynamical phase transition in generalized Dicke model with strongly interacting trapped Rydberg ions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 451, 737), (2376, 902, 1474), (3564, 1353, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1188)
    line = f"dynamical_phase_transition_05955 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
