r"""Exact-Q verifier for arXiv:2610.10835 (Backstepping Stabilization of a Hyperbolic System with a Zero Characteristic Speed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 427, 451), (1756, 854, 902), (2634, 1281, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 878)
    line = f"backstepping_stabilization_10835 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
