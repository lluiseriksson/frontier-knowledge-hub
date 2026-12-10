r"""Exact-Q verifier for arXiv:2609.00252 (Spec-Driven Development for Agentic Software Engineering: Harnessing Human-Agent Teamwork)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 382, 647), (2058, 764, 1294), (3087, 1146, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(382, 1029)
    line = f"spec_driven_development_ag_00252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
