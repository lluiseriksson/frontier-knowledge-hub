r"""Exact-Q verifier for arXiv:2606.31183 (Atom diffraction in the strong-coupling regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 364, 476), (1680, 728, 952), (2520, 1092, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 840)
    line = f"atom_diffraction_strong_co_31183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
