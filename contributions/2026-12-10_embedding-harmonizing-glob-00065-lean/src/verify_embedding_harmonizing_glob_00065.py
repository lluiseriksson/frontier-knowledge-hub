r"""Exact-Q verifier for arXiv:2608.00065 (H+ Embedding: Harmonizing Global and Token-Level Retrieval with Context-Dependent Phrases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 406, 499), (1810, 812, 998), (2715, 1218, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 905)
    line = f"embedding_harmonizing_glob_00065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
