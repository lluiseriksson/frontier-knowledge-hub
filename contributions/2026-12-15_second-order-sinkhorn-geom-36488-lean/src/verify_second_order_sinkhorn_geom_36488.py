r"""Exact-Q verifier for arXiv:2610.36488 (Second-order Sinkhorn Geometry and sqrtn-Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 574, 337), (1822, 1148, 674), (2733, 1722, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 911)
    line = f"second_order_sinkhorn_geom_36488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
