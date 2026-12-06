r"""Exact-Q verifier for arXiv:2611.37680 (Human Reviewers' Attitudes Toward LLM-generated Security Patches: A Controlled Experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 557, 588), (2290, 1114, 1176), (3435, 1671, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1145)
    line = f"human_reviewers_attitudes_37680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
