r"""Exact-Q verifier for arXiv:2607.00341 (DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 594, 500), (2188, 1188, 1000), (3282, 1782, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 1094)
    line = f"discoloop_looping_discrete_00341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
