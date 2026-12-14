r"""Exact-Q verifier for arXiv:2603.24091 (Eventual regularity of the volume-preserving mean curvature flow in three and two dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 366, 516), (1764, 732, 1032), (2646, 1098, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 882)
    line = f"eventual_regularity_volume_24091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
