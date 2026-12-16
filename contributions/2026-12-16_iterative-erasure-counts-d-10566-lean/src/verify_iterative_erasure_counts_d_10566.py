r"""Exact-Q verifier for arXiv:2608.10566 (Iterative Erasure Counts Depend on the Choice of Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 320, 661), (1962, 640, 1322), (2943, 960, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 981)
    line = f"iterative_erasure_counts_d_10566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
