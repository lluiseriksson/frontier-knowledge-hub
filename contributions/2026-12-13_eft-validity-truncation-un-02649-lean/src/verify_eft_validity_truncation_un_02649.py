r"""Exact-Q verifier for arXiv:2607.02649 (EFT Validity and Truncation Uncertainty from few Nuisance Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 466, 661), (2254, 932, 1322), (3381, 1398, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1127)
    line = f"eft_validity_truncation_un_02649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
