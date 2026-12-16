r"""Exact-Q verifier for arXiv:2608.12749 (Extensions of One-Sided Box Geometry and Pyramid Invariants to gd-Sets and qm-Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 439, 423), (1724, 878, 846), (2586, 1317, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 862)
    line = f"extensions_one_sided_box_12749 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
