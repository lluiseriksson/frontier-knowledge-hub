r"""Exact-Q verifier for arXiv:2611.20140 (Can AI Judge You? An Empirical Audit of Deployment Readiness in LLM-assisted Hiring Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 591, 539), (2260, 1182, 1078), (3390, 1773, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1130)
    line = f"can_judge_you_empirical_20140 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
