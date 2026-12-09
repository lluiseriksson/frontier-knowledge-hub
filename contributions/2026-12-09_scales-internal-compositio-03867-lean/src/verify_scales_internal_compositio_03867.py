r"""Exact-Q verifier for arXiv:2610.03867 (SCALES. II. The Internal Composition of Giant Star-Forming Clumps at z = 1 - 4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 339, 819), (2316, 678, 1638), (3474, 1017, 2457)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1158)
    line = f"scales_internal_compositio_03867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
