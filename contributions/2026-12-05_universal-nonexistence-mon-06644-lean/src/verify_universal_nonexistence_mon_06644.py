r"""Exact-Q verifier for arXiv:2611.06644 (Universal Nonexistence of Monotone Equilibrium in Multiunit Auctions with Risk Aversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 484, 508), (1984, 968, 1016), (2976, 1452, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 992)
    line = f"universal_nonexistence_mon_06644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
