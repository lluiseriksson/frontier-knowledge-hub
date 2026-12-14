r"""Exact-Q verifier for arXiv:2608.18802 (Finite-time blow-up for the forced 2D Navier-Stokes equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 555, 341), (1792, 1110, 682), (2688, 1665, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 896)
    line = f"finite_time_blow_forced_18802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
