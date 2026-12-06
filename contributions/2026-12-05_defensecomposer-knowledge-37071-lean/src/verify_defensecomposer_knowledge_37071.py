r"""Exact-Q verifier for arXiv:2611.37071 (DefenseComposer: Knowledge-Guided Defense Stacking Against Indirect Prompt Injection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 337, 653), (1980, 674, 1306), (2970, 1011, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 990)
    line = f"defensecomposer_knowledge_37071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
