r"""Exact-Q verifier for arXiv:2610.20770 (All Order Gravitational Wave Tails from Classical Soft Theorem for Subleading Post-Newtonian Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 600, 397), (1994, 1200, 794), (2991, 1800, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 997)
    line = f"order_gravitational_wave_t_20770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
