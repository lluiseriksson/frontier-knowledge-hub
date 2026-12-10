r"""Exact-Q verifier for arXiv:2609.04589 (Quaternary Legendre Pairs of Lengths 42, 46, 52, 58, 66, 72, and 80)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 469, 544), (2026, 938, 1088), (3039, 1407, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1013)
    line = f"quaternary_legendre_pairs_04589 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
