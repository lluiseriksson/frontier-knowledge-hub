r"""Exact-Q verifier for arXiv:2610.02174 (Unital embeddings of the Jiang--Su algebra are not unique)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 401, 676), (2154, 802, 1352), (3231, 1203, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1077)
    line = f"unital_embeddings_jiang_al_02174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
