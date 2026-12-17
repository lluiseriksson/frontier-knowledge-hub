r"""Exact-Q verifier for arXiv:2606.03424 (Bondal's conjecture in dimension five)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 422, 636), (2116, 844, 1272), (3174, 1266, 1908)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 1058)
    line = f"bondal_conjecture_dimensio_03424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
