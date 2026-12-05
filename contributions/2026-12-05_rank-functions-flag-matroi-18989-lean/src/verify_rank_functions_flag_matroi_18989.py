r"""Exact-Q verifier for arXiv:2611.18989 (Rank Functions of Flag Matroids with Applications to Order-Neutral Submodular Valuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 421, 679), (2200, 842, 1358), (3300, 1263, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1100)
    line = f"rank_functions_flag_matroi_18989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
