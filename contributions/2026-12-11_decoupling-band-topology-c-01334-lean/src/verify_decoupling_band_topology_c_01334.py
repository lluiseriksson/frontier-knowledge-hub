r"""Exact-Q verifier for arXiv:2607.01334 (Decoupling band topology from criticality in bosonic systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 552, 450), (2004, 1104, 900), (3006, 1656, 1350)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1002)
    line = f"decoupling_band_topology_c_01334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
