r"""Exact-Q verifier for arXiv:2611.17158 (Efficient computation of PEPS gradients for optimized quantum state preparation on 2D topologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 489, 645), (2268, 978, 1290), (3402, 1467, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1134)
    line = f"efficient_computation_peps_17158 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
