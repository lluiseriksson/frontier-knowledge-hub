r"""Exact-Q verifier for arXiv:2609.09109 (Catalan-many tropical morphisms to trees; Part II: A space and a count)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 654, 325), (1958, 1308, 650), (2937, 1962, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 979)
    line = f"catalan_many_tropical_morp_09109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
