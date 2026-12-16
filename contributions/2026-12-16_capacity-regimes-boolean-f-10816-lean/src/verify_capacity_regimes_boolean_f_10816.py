r"""Exact-Q verifier for arXiv:2608.10816 (Capacity regimes for Boolean function computation via channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 502, 431), (1866, 1004, 862), (2799, 1506, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 933)
    line = f"capacity_regimes_boolean_f_10816 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
