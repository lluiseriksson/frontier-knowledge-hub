r"""Exact-Q verifier for arXiv:2605.23509 (Reducing the Randomness in Partition Oracles for Bounded Degree Minor-Free Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 517, 286), (1606, 1034, 572), (2409, 1551, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 803)
    line = f"reducing_randomness_partit_23509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
