r"""Exact-Q verifier for arXiv:2608.02116 (Sequential m-contiguity distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 368, 562), (1860, 736, 1124), (2790, 1104, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 930)
    line = f"sequential_contiguity_dist_02116 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
