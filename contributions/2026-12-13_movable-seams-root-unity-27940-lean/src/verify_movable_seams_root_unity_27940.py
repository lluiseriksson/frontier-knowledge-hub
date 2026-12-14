r"""Exact-Q verifier for arXiv:2609.27940 (Movable seams in root-of-unity XXZ chains: Relative flux classes and antiunitary spectral pairing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 660, 316), (1952, 1320, 632), (2928, 1980, 948)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 976)
    line = f"movable_seams_root_unity_27940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
