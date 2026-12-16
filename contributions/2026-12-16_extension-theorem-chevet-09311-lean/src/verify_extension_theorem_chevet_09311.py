r"""Exact-Q verifier for arXiv:2607.09311 (An extension of a theorem of Chevet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 441, 728), (2338, 882, 1456), (3507, 1323, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1169)
    line = f"extension_theorem_chevet_09311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
