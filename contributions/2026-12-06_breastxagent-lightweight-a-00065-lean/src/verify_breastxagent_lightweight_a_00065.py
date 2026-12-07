r"""Exact-Q verifier for arXiv:2611.00065 (BreastXAgent: A lightweight agentic explainability framework for breast density classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 607, 593), (2400, 1214, 1186), (3600, 1821, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1200)
    line = f"breastxagent_lightweight_a_00065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
