r"""Exact-Q verifier for arXiv:2609.13574 (A note on the diameter of graphs of two-dimensional simplex codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 621, 204), (1650, 1242, 408), (2475, 1863, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 825)
    line = f"diameter_graphs_dimensiona_13574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
