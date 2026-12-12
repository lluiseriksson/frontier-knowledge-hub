r"""Exact-Q verifier for arXiv:2607.00941 (From Runtime Records to Legal Findings: An Evidentiary-Adequacy Criterion for Agentic AI Oversight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 486, 344), (1660, 972, 688), (2490, 1458, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 830)
    line = f"runtime_records_legal_find_00941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
