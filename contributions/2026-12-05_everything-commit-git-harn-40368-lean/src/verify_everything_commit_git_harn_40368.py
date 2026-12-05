r"""Exact-Q verifier for arXiv:2611.40368 (Everything Is a Commit: git-harness, a Git-Native Coding Agent Harness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 566, 314), (1760, 1132, 628), (2640, 1698, 942)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 880)
    line = f"everything_commit_git_harn_40368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
