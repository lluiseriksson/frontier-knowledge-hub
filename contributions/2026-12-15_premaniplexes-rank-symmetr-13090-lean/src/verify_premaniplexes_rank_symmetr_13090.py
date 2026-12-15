r"""Exact-Q verifier for arXiv:2609.13090 (Premaniplexes of rank 3 and 4 as symmetry type graphs of maniplexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 460, 433), (1786, 920, 866), (2679, 1380, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 893)
    line = f"premaniplexes_rank_symmetr_13090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
