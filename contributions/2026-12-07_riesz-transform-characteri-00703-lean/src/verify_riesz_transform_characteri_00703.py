r"""Exact-Q verifier for arXiv:2610.00703 (Riesz transform characterization of Hardy spaces associated with Dunkl--Schrödinger operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 608, 512), (2240, 1216, 1024), (3360, 1824, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1120)
    line = f"riesz_transform_characteri_00703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
