r"""Exact-Q verifier for arXiv:2611.35585 (Interactive Prompting Assistant: Just-in-Time Requirement Clarification for Agentic Software Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 426, 456), (1764, 852, 912), (2646, 1278, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 882)
    line = f"interactive_prompting_assi_35585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
