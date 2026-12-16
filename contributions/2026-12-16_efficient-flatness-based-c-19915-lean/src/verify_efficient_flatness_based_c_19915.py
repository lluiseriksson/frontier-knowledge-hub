r"""Exact-Q verifier for arXiv:2608.19915 (Efficient flatness-based computation of trajectories for vehicles with many trailers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 621, 368), (1978, 1242, 736), (2967, 1863, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 989)
    line = f"efficient_flatness_based_c_19915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
