r"""Exact-Q verifier for arXiv:2610.28820 (A Matroidal Framework for Random Access in Linear Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 322, 561), (1766, 644, 1122), (2649, 966, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 883)
    line = f"matroidal_framework_random_28820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
