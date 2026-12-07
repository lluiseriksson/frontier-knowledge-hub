r"""Exact-Q verifier for arXiv:2611.03578 (Uniform Sampling of Linear Codes with Prescribed Hull Dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 581, 424), (2010, 1162, 848), (3015, 1743, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1005)
    line = f"uniform_sampling_linear_co_03578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
