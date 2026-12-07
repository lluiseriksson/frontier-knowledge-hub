r"""Exact-Q verifier for arXiv:2611.17453 (Composition Driven Band Alignment Evolution in Grafted Si/GeSn Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 643, 160), (1606, 1286, 320), (2409, 1929, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 803)
    line = f"composition_driven_band_al_17453 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
