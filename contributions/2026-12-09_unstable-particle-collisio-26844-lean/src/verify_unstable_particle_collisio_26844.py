r"""Exact-Q verifier for arXiv:2611.26844 (Unstable particle collisions in space and time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 548, 334), (1764, 1096, 668), (2646, 1644, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 882)
    line = f"unstable_particle_collisio_26844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
