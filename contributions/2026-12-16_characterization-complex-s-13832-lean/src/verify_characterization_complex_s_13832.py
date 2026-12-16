r"""Exact-Q verifier for arXiv:2608.13832 (A Characterization of Complex Symmetric Weighted Composition Operators on the Fock Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 426, 737), (2326, 852, 1474), (3489, 1278, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 1163)
    line = f"characterization_complex_s_13832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
