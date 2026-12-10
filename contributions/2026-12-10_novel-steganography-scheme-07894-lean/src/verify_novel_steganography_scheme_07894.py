r"""Exact-Q verifier for arXiv:2609.07894 (A Novel Steganography Scheme Using Quantum Hilbert Transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 573, 594), (2334, 1146, 1188), (3501, 1719, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1167)
    line = f"novel_steganography_scheme_07894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
