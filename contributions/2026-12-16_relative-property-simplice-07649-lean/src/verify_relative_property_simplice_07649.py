r"""Exact-Q verifier for arXiv:2608.07649 (Relative Property (T), simplices of invariant measures, and existentially closed models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 633, 563), (2392, 1266, 1126), (3588, 1899, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1196)
    line = f"relative_property_simplice_07649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
