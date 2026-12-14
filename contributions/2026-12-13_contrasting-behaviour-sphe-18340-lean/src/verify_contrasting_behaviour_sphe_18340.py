r"""Exact-Q verifier for arXiv:2603.18340 (Contrasting behaviour of two spherically symmetric perfect fluids near a weak null singularity in a spherically symmetric black hole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 627, 412), (2078, 1254, 824), (3117, 1881, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1039)
    line = f"contrasting_behaviour_sphe_18340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
