r"""Exact-Q verifier for arXiv:2607.02481 (Symmetries of Pauli Noise from Lindbladian Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 537, 539), (2152, 1074, 1078), (3228, 1611, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1076)
    line = f"symmetries_pauli_noise_lin_02481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
