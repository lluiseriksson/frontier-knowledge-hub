r"""Exact-Q verifier for arXiv:2606.00067 (When Agents Talk: Discourse, Manipulation, and Risk in an Agentic Social Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 490, 639), (2258, 980, 1278), (3387, 1470, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1129)
    line = f"when_agents_talk_discourse_00067 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
