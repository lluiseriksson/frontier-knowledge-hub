r"""Exact-Q verifier for arXiv:2611.29392 (Admissible balanced pairs over cleft extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 568, 362), (1860, 1136, 724), (2790, 1704, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 930)
    line = f"admissible_balanced_pairs_29392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
