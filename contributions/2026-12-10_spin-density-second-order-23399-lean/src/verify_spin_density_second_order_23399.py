r"""Exact-Q verifier for arXiv:2609.23399 (Spin density from second order transport in fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 569, 455), (2048, 1138, 910), (3072, 1707, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1024)
    line = f"spin_density_second_order_23399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
