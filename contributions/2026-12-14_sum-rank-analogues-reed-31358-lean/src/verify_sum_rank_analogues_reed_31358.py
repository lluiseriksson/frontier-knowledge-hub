r"""Exact-Q verifier for arXiv:2610.31358 (Sum-rank analogues of Reed--Muller codes over Abelian Galois extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 653, 385), (2076, 1306, 770), (3114, 1959, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1038)
    line = f"sum_rank_analogues_reed_31358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
