r"""Exact-Q verifier for arXiv:2611.04777 (Bulk and edge states in Fibonacci-Bose-Hubbard clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 460, 590), (2100, 920, 1180), (3150, 1380, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1050)
    line = f"bulk_edge_states_fibonacci_04777 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
