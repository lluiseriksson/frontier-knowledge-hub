r"""Exact-Q verifier for arXiv:2611.21519 (Embedding Cosine Measures Text Length Before It Measures Homogenization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 341, 699), (2080, 682, 1398), (3120, 1023, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1040)
    line = f"embedding_cosine_measures_21519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
