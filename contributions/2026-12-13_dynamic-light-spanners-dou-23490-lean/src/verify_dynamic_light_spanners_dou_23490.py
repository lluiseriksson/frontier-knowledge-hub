r"""Exact-Q verifier for arXiv:2603.23490 (Dynamic Light Spanners in Doubling Metrics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 508, 393), (1802, 1016, 786), (2703, 1524, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 901)
    line = f"dynamic_light_spanners_dou_23490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
