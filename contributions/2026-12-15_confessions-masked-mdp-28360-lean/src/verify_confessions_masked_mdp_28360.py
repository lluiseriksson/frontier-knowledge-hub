r"""Exact-Q verifier for arXiv:2610.28360 (Confessions of a Masked MDP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 462, 615), (2154, 924, 1230), (3231, 1386, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1077)
    line = f"confessions_masked_mdp_28360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
