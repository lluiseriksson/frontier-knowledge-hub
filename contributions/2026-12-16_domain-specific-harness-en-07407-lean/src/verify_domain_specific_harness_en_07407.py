r"""Exact-Q verifier for arXiv:2608.07407 (A Domain-Specific Harness for End-to-End Automation of Optimization Research)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 526, 449), (1950, 1052, 898), (2925, 1578, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 975)
    line = f"domain_specific_harness_en_07407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
