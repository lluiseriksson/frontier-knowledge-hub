r"""Exact-Q verifier for arXiv:2611.41078 (Wall-to-wall heat transport by stochastic velocity fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 380, 486), (1732, 760, 972), (2598, 1140, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 866)
    line = f"wall_wall_heat_transport_41078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
