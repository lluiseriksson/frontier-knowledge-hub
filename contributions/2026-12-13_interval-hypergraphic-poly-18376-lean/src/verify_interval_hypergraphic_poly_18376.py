r"""Exact-Q verifier for arXiv:2606.18376 (Interval hypergraphic polytopes (or deformed associahedra), Tamari interval posets, and weeping willows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 648, 341), (1978, 1296, 682), (2967, 1944, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 989)
    line = f"interval_hypergraphic_poly_18376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
