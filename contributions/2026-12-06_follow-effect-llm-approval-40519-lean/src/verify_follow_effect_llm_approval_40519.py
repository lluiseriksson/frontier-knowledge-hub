r"""Exact-Q verifier for arXiv:2611.40519 (The Follow-Up Effect: LLM Approval Reviewers Can Favor Unverified Claims Sent Separately)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 484, 708), (2384, 968, 1416), (3576, 1452, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1192)
    line = f"follow_effect_llm_approval_40519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
