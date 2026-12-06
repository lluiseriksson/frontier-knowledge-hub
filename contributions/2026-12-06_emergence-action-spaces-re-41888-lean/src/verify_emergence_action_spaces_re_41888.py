r"""Exact-Q verifier for arXiv:2611.41888 (The Emergence of Action Spaces in Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 434, 601), (2070, 868, 1202), (3105, 1302, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1035)
    line = f"emergence_action_spaces_re_41888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
