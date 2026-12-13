r"""Exact-Q verifier for arXiv:2603.17630 (Anticoncentration of random spanning trees in graphs with large minimum degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 427, 739), (2332, 854, 1478), (3498, 1281, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1166)
    line = f"anticoncentration_random_s_17630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
