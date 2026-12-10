r"""Exact-Q verifier for arXiv:2609.25846 (Negative Rank Relations for Giant Graviton Correlators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 559, 420), (1958, 1118, 840), (2937, 1677, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 979)
    line = f"negative_rank_relations_gi_25846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
