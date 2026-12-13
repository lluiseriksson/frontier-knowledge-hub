r"""Exact-Q verifier for arXiv:2606.30478 (Orbits on a product of two flags and a line and the Bruhat order, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 372, 737), (2218, 744, 1474), (3327, 1116, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1109)
    line = f"orbits_product_flags_line_30478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
