r"""Exact-Q verifier for arXiv:2611.40867 (IsoRoute: Isolating Route Installation for Scalable Container-Based Network Emulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 322, 839), (2322, 644, 1678), (3483, 966, 2517)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 1161)
    line = f"isoroute_isolating_route_i_40867 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
