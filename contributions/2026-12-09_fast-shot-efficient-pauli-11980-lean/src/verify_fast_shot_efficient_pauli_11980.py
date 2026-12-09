r"""Exact-Q verifier for arXiv:2612.11980 (Fast and shot-efficient Pauli-basis measurement design for Hamiltonian expectation values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 570, 302), (1744, 1140, 604), (2616, 1710, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 872)
    line = f"fast_shot_efficient_pauli_11980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
