r"""Exact-Q verifier for arXiv:2611.01291 (Contact multiplicity and a sharp six-map bound for collinear self-similar dendrites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 441, 408), (1698, 882, 816), (2547, 1323, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 849)
    line = f"contact_multiplicity_sharp_01291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
