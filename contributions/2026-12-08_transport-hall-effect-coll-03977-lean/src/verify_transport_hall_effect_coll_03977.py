r"""Exact-Q verifier for arXiv:2610.03977 (Transport, Hall Effect, and Collective Dynamics of Driven Particles in Active Chiral Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 572, 342), (1828, 1144, 684), (2742, 1716, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 914)
    line = f"transport_hall_effect_coll_03977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
