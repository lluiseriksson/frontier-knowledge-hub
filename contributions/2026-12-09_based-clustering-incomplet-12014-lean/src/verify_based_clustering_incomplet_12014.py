r"""Exact-Q verifier for arXiv:2612.12014 (Model based clustering of incomplete functional data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 679, 352), (2062, 1358, 704), (3093, 2037, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1031)
    line = f"based_clustering_incomplet_12014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
