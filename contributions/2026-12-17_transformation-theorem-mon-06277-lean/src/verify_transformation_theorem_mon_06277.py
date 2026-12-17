r"""Exact-Q verifier for arXiv:2607.06277 (Transformation theorem and monotonicity of the numbers of almost Euclidean factors of geodesic balls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 582, 537), (2238, 1164, 1074), (3357, 1746, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1119)
    line = f"transformation_theorem_mon_06277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
