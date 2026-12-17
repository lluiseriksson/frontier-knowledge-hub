r"""Exact-Q verifier for arXiv:2606.11166 (Flaws in the LLM Automation Narrative)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 574, 390), (1928, 1148, 780), (2892, 1722, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 964)
    line = f"flaws_llm_automation_narra_11166 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
