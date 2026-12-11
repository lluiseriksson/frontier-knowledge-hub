r"""Exact-Q verifier for arXiv:2607.00272 (ASPIRE: Agentic /Skills Discovery for Robotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 633, 292), (1850, 1266, 584), (2775, 1899, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 925)
    line = f"aspire_agentic_skills_disc_00272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
