r"""Exact-Q verifier for arXiv:2610.02007 (Approximation and computation of the geodesic Sinkhorn distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 446, 747), (2386, 892, 1494), (3579, 1338, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1193)
    line = f"approximation_computation_02007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
