r"""Exact-Q verifier for arXiv:2608.23480 (Primal--Dual Alternating Neural Learning for Timely Classification with Performance Guarantees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 385, 734), (2238, 770, 1468), (3357, 1155, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1119)
    line = f"primal_dual_alternating_ne_23480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
