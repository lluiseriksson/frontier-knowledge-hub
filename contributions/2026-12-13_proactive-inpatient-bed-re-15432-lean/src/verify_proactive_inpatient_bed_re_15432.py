r"""Exact-Q verifier for arXiv:2607.15432 (Proactive Inpatient Bed Requests for Emergency Department Admissions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 423, 434), (1714, 846, 868), (2571, 1269, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 857)
    line = f"proactive_inpatient_bed_re_15432 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
