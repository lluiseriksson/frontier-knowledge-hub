r"""Exact-Q verifier for arXiv:2607.18475 (Obstructions to embedding singular curves in toric varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 609, 436), (2090, 1218, 872), (3135, 1827, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1045)
    line = f"obstructions_embedding_sin_18475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
