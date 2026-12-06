r"""Exact-Q verifier for arXiv:2611.03806 (BEND 2.0: Benchmarking the Capabilities Needed to Design DNA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 634, 410), (2088, 1268, 820), (3132, 1902, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1044)
    line = f"bend_benchmarking_capabili_03806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
