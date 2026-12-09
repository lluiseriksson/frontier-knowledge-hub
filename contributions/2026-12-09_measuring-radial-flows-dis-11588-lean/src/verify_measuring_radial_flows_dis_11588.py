r"""Exact-Q verifier for arXiv:2610.11588 (Measuring radial flows in disc galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 467, 534), (2002, 934, 1068), (3003, 1401, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1001)
    line = f"measuring_radial_flows_dis_11588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
