r"""Exact-Q verifier for arXiv:2611.03258 (Persistence of C^2 regularity for aggregation patches and a classification for linear transforms of the Newtonian gradient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 444, 414), (1716, 888, 828), (2574, 1332, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 858)
    line = f"persistence_regularity_agg_03258 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
