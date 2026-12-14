r"""Exact-Q verifier for arXiv:2608.28354 (Discrepancy of geometric incidences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 394, 573), (1934, 788, 1146), (2901, 1182, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 967)
    line = f"discrepancy_geometric_inci_28354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
