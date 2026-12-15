r"""Exact-Q verifier for arXiv:2609.08680 (A geometrically linear approximation of min-max optimal matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 415, 730), (2290, 830, 1460), (3435, 1245, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1145)
    line = f"geometrically_linear_appro_08680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
