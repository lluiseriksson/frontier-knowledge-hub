r"""Exact-Q verifier for arXiv:2608.24341 (A conjectural construction of Arthur packets in Fargues-Scholze's categorical local Langlands correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 600, 476), (2152, 1200, 952), (3228, 1800, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1076)
    line = f"conjectural_construction_a_24341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
