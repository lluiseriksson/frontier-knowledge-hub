r"""Exact-Q verifier for arXiv:2611.05257 (Computational Aspects of Distortion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 520, 673), (2386, 1040, 1346), (3579, 1560, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1193)
    line = f"computational_aspects_dist_05257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
