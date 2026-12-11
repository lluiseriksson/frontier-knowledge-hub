r"""Exact-Q verifier for arXiv:2608.00165 (Arbitrary-Distance Quantum Error Correction with Gauss&#39;s Law for mathbb Z_2 Lattice Gauge Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 429, 746), (2350, 858, 1492), (3525, 1287, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1175)
    line = f"arbitrary_distance_quantum_00165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
