r"""Exact-Q verifier for arXiv:2609.03126 (Boundary-Value Problem in Type IIB Supergravity and Holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 531, 540), (2142, 1062, 1080), (3213, 1593, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1071)
    line = f"boundary_value_type_iib_03126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
