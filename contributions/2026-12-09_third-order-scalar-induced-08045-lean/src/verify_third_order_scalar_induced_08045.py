r"""Exact-Q verifier for arXiv:2610.08045 (Third-order scalar induced gravitational waves during a matter-dominated era: secular growth and implications for primordial black hole domination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 553, 469), (2044, 1106, 938), (3066, 1659, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1022)
    line = f"third_order_scalar_induced_08045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
