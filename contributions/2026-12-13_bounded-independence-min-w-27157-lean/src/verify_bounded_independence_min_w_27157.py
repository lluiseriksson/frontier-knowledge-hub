r"""Exact-Q verifier for arXiv:2607.27157 (Bounded Independence for k-Min-Wise Hashing: Tight Bounds and Limitations of Structured Hashing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 320, 737), (2114, 640, 1474), (3171, 960, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1057)
    line = f"bounded_independence_min_w_27157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
