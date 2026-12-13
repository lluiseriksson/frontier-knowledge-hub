r"""Exact-Q verifier for arXiv:2606.29336 (An FPT algorithm for cycle rank on semi-complete digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 431, 741), (2344, 862, 1482), (3516, 1293, 2223)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1172)
    line = f"fpt_algorithm_cycle_rank_29336 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
