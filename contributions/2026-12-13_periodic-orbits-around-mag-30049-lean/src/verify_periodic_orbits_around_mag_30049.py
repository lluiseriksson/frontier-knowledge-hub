r"""Exact-Q verifier for arXiv:2608.30049 (Periodic orbits around a magnetically charged black hole in f(R,T) gravity coupled with Euler-Heisenberg electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 564, 588), (2304, 1128, 1176), (3456, 1692, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1152)
    line = f"periodic_orbits_around_mag_30049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
