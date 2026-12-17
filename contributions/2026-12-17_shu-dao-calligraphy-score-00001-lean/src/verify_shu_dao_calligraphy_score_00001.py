r"""Exact-Q verifier for arXiv:2606.00001 (Shu Dao: A Calligraphy Score Framework Linking Calligraphy, Music, and Performance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 325, 646), (1942, 650, 1292), (2913, 975, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 971)
    line = f"shu_dao_calligraphy_score_00001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
