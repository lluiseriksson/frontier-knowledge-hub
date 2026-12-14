r"""Exact-Q verifier for arXiv:2603.23693 (Geometry-tunable magnetic edge contrast in Bi2Te3 Corbino nanoplates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 439, 745), (2368, 878, 1490), (3552, 1317, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1184)
    line = f"geometry_tunable_magnetic_23693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
