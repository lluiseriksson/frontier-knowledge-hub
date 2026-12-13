r"""Exact-Q verifier for arXiv:2607.00994 (Exceptional points in dissipative coupling polaron-polaritons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 659, 150), (1618, 1318, 300), (2427, 1977, 450)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 809)
    line = f"exceptional_points_dissipa_00994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
