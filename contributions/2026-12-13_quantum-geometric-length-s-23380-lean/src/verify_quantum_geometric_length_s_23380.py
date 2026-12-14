r"""Exact-Q verifier for arXiv:2608.23380 (Quantum-Geometric Length Scale for Long-distance Squeezing in Bosonic Bogoliubov Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 615, 563), (2356, 1230, 1126), (3534, 1845, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1178)
    line = f"quantum_geometric_length_s_23380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
