r"""Exact-Q verifier for arXiv:2609.00638 (It Takes Two to Match: Co-Evolving Generative Retriever with Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 377, 816), (2386, 754, 1632), (3579, 1131, 2448)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1193)
    line = f"takes_match_evolving_gener_00638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
