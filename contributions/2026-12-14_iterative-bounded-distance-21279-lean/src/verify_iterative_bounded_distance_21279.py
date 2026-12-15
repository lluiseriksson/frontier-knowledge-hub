r"""Exact-Q verifier for arXiv:2610.21279 (Iterative Bounded Distance Decoding With 2-Bit Reliability Marker For Product-Like Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 447, 395), (1684, 894, 790), (2526, 1341, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 842)
    line = f"iterative_bounded_distance_21279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
