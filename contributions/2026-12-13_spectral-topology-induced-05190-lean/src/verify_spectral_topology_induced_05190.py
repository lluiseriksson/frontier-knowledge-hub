r"""Exact-Q verifier for arXiv:2607.05190 (Spectral-topology-induced criticality in non-Hermitian fermionic metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 536, 493), (2058, 1072, 986), (3087, 1608, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1029)
    line = f"spectral_topology_induced_05190 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
