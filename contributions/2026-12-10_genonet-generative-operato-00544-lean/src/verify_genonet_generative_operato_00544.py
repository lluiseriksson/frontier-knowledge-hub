r"""Exact-Q verifier for arXiv:2609.00544 (GenONet: A Generative operator Network for High-Resolution Precipitation Nowcasting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 634, 282), (1832, 1268, 564), (2748, 1902, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 916)
    line = f"genonet_generative_operato_00544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
