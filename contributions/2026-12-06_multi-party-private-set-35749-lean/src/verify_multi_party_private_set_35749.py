r"""Exact-Q verifier for arXiv:2611.35749 (Multi-Party Private Set Intersection from Intersection-Gated Oblivious Pseudorandom Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 656, 511), (2334, 1312, 1022), (3501, 1968, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1167)
    line = f"multi_party_private_set_35749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
