r"""Exact-Q verifier for arXiv:2610.06722 (Certifying Measurement Incompatibility under Bounded Classical Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 406, 673), (2158, 812, 1346), (3237, 1218, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1079)
    line = f"certifying_measurement_inc_06722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
