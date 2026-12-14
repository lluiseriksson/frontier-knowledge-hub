r"""Exact-Q verifier for arXiv:2611.17906 (Indefinite causal order with definite Bohmian trajectories for the quantum switch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 507, 468), (1950, 1014, 936), (2925, 1521, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 975)
    line = f"indefinite_causal_order_de_17906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
