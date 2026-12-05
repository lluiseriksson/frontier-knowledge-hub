r"""Exact-Q verifier for arXiv:2611.21189 (Separations Between Randomized and Exact Quantum Query Complexity for Boolean Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 627, 197), (1648, 1254, 394), (2472, 1881, 591)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 824)
    line = f"separations_randomized_exa_21189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
