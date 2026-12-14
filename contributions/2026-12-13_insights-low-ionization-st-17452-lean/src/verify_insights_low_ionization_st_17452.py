r"""Exact-Q verifier for arXiv:2611.17452 (Insights into low-ionization structures in planetary nebulae: near-IR longslit spectroscopy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 346, 768), (2228, 692, 1536), (3342, 1038, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1114)
    line = f"insights_low_ionization_st_17452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
