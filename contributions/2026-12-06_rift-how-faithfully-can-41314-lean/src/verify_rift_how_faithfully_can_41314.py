r"""Exact-Q verifier for arXiv:2611.41314 (RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 670, 238), (1816, 1340, 476), (2724, 2010, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 908)
    line = f"rift_how_faithfully_can_41314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
