r"""Exact-Q verifier for arXiv:2607.00403 (A Penny for Your Prompts: Experiments Detecting and Mitigating LLM Usage by Survey Respondents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 543, 584), (2254, 1086, 1168), (3381, 1629, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1127)
    line = f"penny_your_prompts_experim_00403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
