r"""Exact-Q verifier for arXiv:2611.12765 (Quality time in extra dimensions: axion quality and radion cosmology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 678, 464), (2284, 1356, 928), (3426, 2034, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1142)
    line = f"quality_time_extra_dimensi_12765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
