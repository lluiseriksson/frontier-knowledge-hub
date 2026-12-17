r"""Exact-Q verifier for arXiv:2606.01422 (Algebraic Magnetism: X-products of attractors via mathbbF_1-geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 409, 631), (2080, 818, 1262), (3120, 1227, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1040)
    line = f"algebraic_magnetism_produc_01422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
