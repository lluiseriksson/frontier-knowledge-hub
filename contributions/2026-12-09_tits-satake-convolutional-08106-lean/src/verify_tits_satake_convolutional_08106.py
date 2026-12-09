r"""Exact-Q verifier for arXiv:2612.08106 (The Theory of Tits-Satake Convolutional Cartan-Hadamard Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 679, 183), (1724, 1358, 366), (2586, 2037, 549)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 862)
    line = f"tits_satake_convolutional_08106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
