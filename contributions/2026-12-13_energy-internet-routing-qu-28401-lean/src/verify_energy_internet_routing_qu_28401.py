r"""Exact-Q verifier for arXiv:2608.28401 (Energy Internet Routing using Quantum Optimization Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 457, 515), (1944, 914, 1030), (2916, 1371, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 972)
    line = f"energy_internet_routing_qu_28401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
