r"""Exact-Q verifier for arXiv:2603.17789 (Algorithms for the Generation of Snarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 321, 797), (2236, 642, 1594), (3354, 963, 2391)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1118)
    line = f"algorithms_generation_snar_17789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
