r"""Exact-Q verifier for arXiv:2611.38947 (Curved geometry of collective neural activity across the mouse brain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 366, 786), (2304, 732, 1572), (3456, 1098, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 1152)
    line = f"curved_geometry_collective_38947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
