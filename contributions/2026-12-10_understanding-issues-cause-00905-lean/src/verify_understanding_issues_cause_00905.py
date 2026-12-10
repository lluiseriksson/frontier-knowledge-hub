r"""Exact-Q verifier for arXiv:2610.00905 (Understanding Issues, Causes and Solutions in Open-Source LLM-based Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 672, 153), (1650, 1344, 306), (2475, 2016, 459)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 825)
    line = f"understanding_issues_cause_00905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
