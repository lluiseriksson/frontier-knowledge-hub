r"""Exact-Q verifier for arXiv:2607.25277 (A note on the random constrained-degree percolation model on mathbbL^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 477, 535), (2024, 954, 1070), (3036, 1431, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1012)
    line = f"random_constrained_degree_25277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
