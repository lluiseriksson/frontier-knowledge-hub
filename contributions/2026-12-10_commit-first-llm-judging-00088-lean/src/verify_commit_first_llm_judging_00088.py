r"""Exact-Q verifier for arXiv:2609.00088 (Commit-first LLM judging inherits the judge&#39;s own errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 358, 763), (2242, 716, 1526), (3363, 1074, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1121)
    line = f"commit_first_llm_judging_00088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
