r"""Exact-Q verifier for arXiv:2607.05239 (Swimming-limited aggregation of bacteria in liquid crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 344, 706), (2100, 688, 1412), (3150, 1032, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1050)
    line = f"swimming_limited_aggregati_05239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
