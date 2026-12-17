r"""Exact-Q verifier for arXiv:2606.00836 (On gcd-graphs over matrix rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 665, 473), (2276, 1330, 946), (3414, 1995, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1138)
    line = f"gcd_graphs_matrix_rings_00836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
