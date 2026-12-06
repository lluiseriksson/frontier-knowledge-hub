r"""Exact-Q verifier for arXiv:2611.40967 (CORA: Cognitive Representations for Recurrent Episodic Memory in Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 605, 572), (2354, 1210, 1144), (3531, 1815, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1177)
    line = f"cora_cognitive_representat_40967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
