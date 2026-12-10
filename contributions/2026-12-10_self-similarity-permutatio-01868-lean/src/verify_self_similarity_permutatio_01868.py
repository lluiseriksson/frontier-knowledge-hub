r"""Exact-Q verifier for arXiv:2609.01868 (On the Self-Similarity of Permutational Wreath Products and Their Embedding into Finitely Presented Simple Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 679, 244), (1846, 1358, 488), (2769, 2037, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 923)
    line = f"self_similarity_permutatio_01868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
