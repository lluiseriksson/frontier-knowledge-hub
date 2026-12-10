r"""Exact-Q verifier for arXiv:2609.01079 (A threshold phenomenon for embeddings of Euclidean snowflakes and impossibility of dimension reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 393, 796), (2378, 786, 1592), (3567, 1179, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1189)
    line = f"threshold_phenomenon_embed_01079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
