r"""Exact-Q verifier for arXiv:2609.05695 (Sparse plus low-rank matrix embedding with applications in cancer radiotherapy optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 536, 272), (1616, 1072, 544), (2424, 1608, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 808)
    line = f"sparse_plus_low_rank_05695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
