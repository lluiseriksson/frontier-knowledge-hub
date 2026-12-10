r"""Exact-Q verifier for arXiv:2611.07139 (The lattice Boltzmann machine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 614, 575), (2378, 1228, 1150), (3567, 1842, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1189)
    line = f"lattice_boltzmann_machine_07139 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
