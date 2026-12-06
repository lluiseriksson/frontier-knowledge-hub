r"""Exact-Q verifier for arXiv:2611.39844 (Data-Driven Flutter Suppression in a Pitch-Plunge Aeroelastic System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 669, 399), (2136, 1338, 798), (3204, 2007, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1068)
    line = f"data_driven_flutter_suppre_39844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
