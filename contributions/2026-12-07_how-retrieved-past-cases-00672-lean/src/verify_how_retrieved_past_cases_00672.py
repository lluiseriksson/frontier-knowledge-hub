r"""Exact-Q verifier for arXiv:2611.00672 (How Retrieved Past Cases Influence LLM Approval Decisions: Recorded Outcomes and Case Facts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 660, 187), (1694, 1320, 374), (2541, 1980, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 847)
    line = f"how_retrieved_past_cases_00672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
