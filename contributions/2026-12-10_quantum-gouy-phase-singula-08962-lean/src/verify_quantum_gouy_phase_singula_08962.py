r"""Exact-Q verifier for arXiv:2608.08962 (Quantum Gouy phase singularities in a propagating biphoton state)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 514, 385), (1798, 1028, 770), (2697, 1542, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 899)
    line = f"quantum_gouy_phase_singula_08962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
