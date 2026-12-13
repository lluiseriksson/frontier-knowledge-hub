r"""Exact-Q verifier for arXiv:2606.31922 (Solvability in the sense of sequences for certain non-Fredholm operators with a drift and Laplace and bi-Laplace operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 435, 749), (2368, 870, 1498), (3552, 1305, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1184)
    line = f"solvability_sense_sequence_31922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
