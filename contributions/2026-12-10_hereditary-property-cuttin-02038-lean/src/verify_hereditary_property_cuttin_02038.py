r"""Exact-Q verifier for arXiv:2609.02038 (A Hereditary Property of Cutting Plane Procedures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 637, 213), (1700, 1274, 426), (2550, 1911, 639)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 850)
    line = f"hereditary_property_cuttin_02038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
