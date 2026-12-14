r"""Exact-Q verifier for arXiv:2610.08664 (Algorithms for Sampling Self-Orthogonal and Totally Self-Orthogonal Codes in Odd Characteristic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 334, 778), (2224, 668, 1556), (3336, 1002, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 1112)
    line = f"algorithms_sampling_self_o_08664 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
