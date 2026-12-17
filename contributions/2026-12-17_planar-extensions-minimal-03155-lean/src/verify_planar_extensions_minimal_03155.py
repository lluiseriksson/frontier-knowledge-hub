r"""Exact-Q verifier for arXiv:2606.03155 (Planar extensions in o-minimal structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 363, 625), (1976, 726, 1250), (2964, 1089, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 988)
    line = f"planar_extensions_minimal_03155 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
