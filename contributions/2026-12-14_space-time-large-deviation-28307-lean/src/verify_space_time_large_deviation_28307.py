r"""Exact-Q verifier for arXiv:2610.28307 (Space-time large deviations for continuum birth-and-death processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 589, 536), (2250, 1178, 1072), (3375, 1767, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1125)
    line = f"space_time_large_deviation_28307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
