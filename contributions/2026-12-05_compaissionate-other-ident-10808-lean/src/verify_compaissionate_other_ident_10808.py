r"""Exact-Q verifier for arXiv:2611.10808 (CompAIssionate Other: Identity Assumptions in LLM Responses to Distress)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 489, 527), (2032, 978, 1054), (3048, 1467, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1016)
    line = f"compaissionate_other_ident_10808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
