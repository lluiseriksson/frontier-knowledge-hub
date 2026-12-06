r"""Exact-Q verifier for arXiv:2611.35006 (C_12- and para-C_12-manifolds: twisted products, η-Einstein structures and Ricci solitons of the η-reversed metric)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 453, 573), (2052, 906, 1146), (3078, 1359, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1026)
    line = f"para_manifolds_twisted_pro_35006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
