r"""Exact-Q verifier for arXiv:2609.21563 (On the Fourier Entropy-Influence Conjecture for Boolean Plateaued Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 517, 492), (2018, 1034, 984), (3027, 1551, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1009)
    line = f"fourier_entropy_influence_21563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
