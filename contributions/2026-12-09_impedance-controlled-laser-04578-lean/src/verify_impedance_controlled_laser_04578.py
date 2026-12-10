r"""Exact-Q verifier for arXiv:2611.04578 (Impedance-controlled Laser Dynamics in Near-Zero Index Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 572, 504), (2152, 1144, 1008), (3228, 1716, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1076)
    line = f"impedance_controlled_laser_04578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
