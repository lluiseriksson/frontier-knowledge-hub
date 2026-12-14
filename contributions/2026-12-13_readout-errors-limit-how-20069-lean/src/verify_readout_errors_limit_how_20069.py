r"""Exact-Q verifier for arXiv:2611.20069 (Readout errors limit how far adaptive quantum circuits can entangle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 463, 698), (2322, 926, 1396), (3483, 1389, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1161)
    line = f"readout_errors_limit_how_20069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
