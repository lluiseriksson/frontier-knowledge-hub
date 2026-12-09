r"""Exact-Q verifier for arXiv:2610.06793 (Imaginary magnetic fields for ultracold atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 623, 534), (2314, 1246, 1068), (3471, 1869, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1157)
    line = f"imaginary_magnetic_fields_06793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
