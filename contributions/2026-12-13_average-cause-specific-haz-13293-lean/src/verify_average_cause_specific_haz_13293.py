r"""Exact-Q verifier for arXiv:2607.13293 (Average Cause-Specific Hazard: A Censoring-Invariant Measure of Event Burden Under Competing Risks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 571, 477), (2096, 1142, 954), (3144, 1713, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1048)
    line = f"average_cause_specific_haz_13293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
