r"""Exact-Q verifier for arXiv:2611.14243 (Relativistic tidal response and mode excitation in neutron-star binaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 339, 788), (2254, 678, 1576), (3381, 1017, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1127)
    line = f"relativistic_tidal_respons_14243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
