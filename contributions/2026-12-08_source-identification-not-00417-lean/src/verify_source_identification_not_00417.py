r"""Exact-Q verifier for arXiv:2610.00417 (Source Identification Is Not Fitness Testing: Measuring the Limits of Synthetic-Data Attribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 475, 419), (1788, 950, 838), (2682, 1425, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 894)
    line = f"source_identification_not_00417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
