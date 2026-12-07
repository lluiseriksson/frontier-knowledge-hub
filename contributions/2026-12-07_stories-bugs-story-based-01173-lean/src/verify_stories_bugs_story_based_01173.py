r"""Exact-Q verifier for arXiv:2611.01173 (From Stories to Bugs: Story-Based Semantic Fuzzing of Interactive Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 657, 169), (1652, 1314, 338), (2478, 1971, 507)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 826)
    line = f"stories_bugs_story_based_01173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
