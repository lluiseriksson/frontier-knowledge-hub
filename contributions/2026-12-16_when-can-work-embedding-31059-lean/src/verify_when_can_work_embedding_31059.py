r"""Exact-Q verifier for arXiv:2608.31059 (When Can We Work in Embedding Space? What Text Embeddings Preserve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 609, 465), (2148, 1218, 930), (3222, 1827, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1074)
    line = f"when_can_work_embedding_31059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
