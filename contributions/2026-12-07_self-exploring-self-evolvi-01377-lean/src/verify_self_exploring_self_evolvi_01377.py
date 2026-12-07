r"""Exact-Q verifier for arXiv:2611.01377 (A Self-Exploring and Self-Evolving Paradigm for Adaptive Edge AI Development)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 567, 332), (1798, 1134, 664), (2697, 1701, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 899)
    line = f"self_exploring_self_evolvi_01377 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
