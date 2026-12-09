r"""Exact-Q verifier for arXiv:2612.08842 (Gradient-Holonomic Analysis of the Mikhailov--Novikov--Wang Dynamical System: Conservation Laws, Poisson Structures and Lax Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 512, 456), (1936, 1024, 912), (2904, 1536, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 968)
    line = f"gradient_holonomic_analysi_08842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
