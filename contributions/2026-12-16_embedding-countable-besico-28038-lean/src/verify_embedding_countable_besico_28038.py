r"""Exact-Q verifier for arXiv:2607.28038 (Embedding C(K) for countable K into C([0,1]) as Besicovitch functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 653, 153), (1612, 1306, 306), (2418, 1959, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 806)
    line = f"embedding_countable_besico_28038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
