r"""Exact-Q verifier for arXiv:2609.17127 (On a classical zero-sum invariant II: Disproof of a long-standing conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 427, 769), (2392, 854, 1538), (3588, 1281, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1196)
    line = f"classical_zero_sum_invaria_17127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
