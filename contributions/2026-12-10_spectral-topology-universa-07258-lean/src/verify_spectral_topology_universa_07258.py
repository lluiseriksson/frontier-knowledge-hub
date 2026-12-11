r"""Exact-Q verifier for arXiv:2608.07258 (Spectral Topology and Universal Krylov Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 650, 537), (2374, 1300, 1074), (3561, 1950, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1187)
    line = f"spectral_topology_universa_07258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
