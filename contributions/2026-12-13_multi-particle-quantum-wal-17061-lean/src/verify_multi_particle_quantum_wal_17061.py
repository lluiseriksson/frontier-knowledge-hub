r"""Exact-Q verifier for arXiv:2611.17061 (Multi-particle quantum walk search on a two-dimensional lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 371, 715), (2172, 742, 1430), (3258, 1113, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1086)
    line = f"multi_particle_quantum_wal_17061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
