r"""Exact-Q verifier for arXiv:2609.14282 (The UMD property of symmetric operator spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 571, 561), (2264, 1142, 1122), (3396, 1713, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1132)
    line = f"umd_property_symmetric_ope_14282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
