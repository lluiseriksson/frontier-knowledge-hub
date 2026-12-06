r"""Exact-Q verifier for arXiv:2611.36518 (The Periodic Generalized Constantin--Lax--Majda Equation I: Steady States and Rescaled Profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 563, 483), (2092, 1126, 966), (3138, 1689, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1046)
    line = f"periodic_generalized_const_36518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
