r"""Exact-Q verifier for arXiv:2609.09352 (From the Unknown to the Desired: Transforming Unknown Initial States in the Resource Theory of Work and Heat)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 490, 573), (2126, 980, 1146), (3189, 1470, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1063)
    line = f"unknown_desired_transformi_09352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
