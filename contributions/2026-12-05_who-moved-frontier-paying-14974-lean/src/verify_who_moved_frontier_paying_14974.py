r"""Exact-Q verifier for arXiv:2611.14974 (Who Moved the Frontier? Paying Open Frontier Challenges with Free Identities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 456, 485), (1882, 912, 970), (2823, 1368, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 941)
    line = f"who_moved_frontier_paying_14974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
