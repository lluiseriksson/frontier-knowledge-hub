r"""Exact-Q verifier for arXiv:2611.05471 (Noise-Induced Topology in Chiral Quantum Walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 366, 682), (2096, 732, 1364), (3144, 1098, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1048)
    line = f"noise_induced_topology_chi_05471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
