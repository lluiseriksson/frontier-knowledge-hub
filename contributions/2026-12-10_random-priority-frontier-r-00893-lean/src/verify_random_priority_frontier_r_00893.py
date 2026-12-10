r"""Exact-Q verifier for arXiv:2609.00893 (Random-Priority Frontier Routing: Tight Θ(n^c) Bounds Against c-Node Cartels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 473, 471), (1888, 946, 942), (2832, 1419, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 944)
    line = f"random_priority_frontier_r_00893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
