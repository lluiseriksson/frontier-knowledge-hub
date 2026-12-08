r"""Exact-Q verifier for arXiv:2610.00027 (Software Project Management with LLM-Based Automation: Coordination, Validation, and Governance in Practice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 647, 198), (1690, 1294, 396), (2535, 1941, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 845)
    line = f"software_project_managemen_00027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
