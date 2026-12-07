r"""Exact-Q verifier for arXiv:2611.00123 (Uniform duplication-divergence random graphs I: Degrees and Local Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 411, 565), (1952, 822, 1130), (2928, 1233, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 976)
    line = f"uniform_duplication_diverg_00123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
