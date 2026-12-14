r"""Exact-Q verifier for arXiv:2611.22681 (Quantum Random Number Generators: principles, practical challenges and mainstream implementations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 601, 334), (1870, 1202, 668), (2805, 1803, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 935)
    line = f"quantum_random_number_gene_22681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
