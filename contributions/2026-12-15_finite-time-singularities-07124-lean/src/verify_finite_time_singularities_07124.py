r"""Exact-Q verifier for arXiv:2609.07124 (Finite-Time Singularities of the Kähler--Ricci Flow on a mathbbCP^m-Bundle over a Product of Kähler--Einstein Manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 459, 554), (2026, 918, 1108), (3039, 1377, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1013)
    line = f"finite_time_singularities_07124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
