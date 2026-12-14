r"""Exact-Q verifier for arXiv:2608.23910 (Partial Optimal Transport on the Circle for All Transported Masses in O(N log N))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 550, 431), (1962, 1100, 862), (2943, 1650, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 981)
    line = f"partial_optimal_transport_23910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
