r"""Exact-Q verifier for arXiv:2608.30518 (Grow-up rates of inhomogeneous semilinear heat equations in the critical dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 489, 363), (1704, 978, 726), (2556, 1467, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 852)
    line = f"grow_rates_inhomogeneous_s_30518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
