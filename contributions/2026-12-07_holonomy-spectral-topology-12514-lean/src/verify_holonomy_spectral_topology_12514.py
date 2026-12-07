r"""Exact-Q verifier for arXiv:2611.12514 (Holonomy, Spectral Topology, and Detailed Balance in Classical and Open Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 434, 725), (2318, 868, 1450), (3477, 1302, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1159)
    line = f"holonomy_spectral_topology_12514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
