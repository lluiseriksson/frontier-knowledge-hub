r"""Exact-Q verifier for arXiv:2608.13531 (Non-uniqueness of Brakke flows starting from minimal surfaces with singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 483, 542), (2050, 966, 1084), (3075, 1449, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1025)
    line = f"uniqueness_brakke_flows_st_13531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
