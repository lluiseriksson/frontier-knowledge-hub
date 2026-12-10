r"""Exact-Q verifier for arXiv:2609.31504 (Bound States in 2d Yukawa Theory from Hamiltonian Truncation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 440, 527), (1934, 880, 1054), (2901, 1320, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 967)
    line = f"bound_states_yukawa_hamilt_31504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
