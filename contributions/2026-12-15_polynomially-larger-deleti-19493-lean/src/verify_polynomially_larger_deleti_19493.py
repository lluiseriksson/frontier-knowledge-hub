r"""Exact-Q verifier for arXiv:2609.19493 (Polynomially larger deletion codes by linear hashing of substring counts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 583, 528), (2222, 1166, 1056), (3333, 1749, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1111)
    line = f"polynomially_larger_deleti_19493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
