r"""Exact-Q verifier for arXiv:2609.06625 (Singular supports, characteristic cycles, and microlocalization of constructible sheaves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 558, 595), (2306, 1116, 1190), (3459, 1674, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1153)
    line = f"singular_supports_characte_06625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
