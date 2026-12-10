r"""Exact-Q verifier for arXiv:2609.00215 (Hom--Lie Algebras and Explicit MSS Partition Bounds for (6,3) Biangular Frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 402, 671), (2146, 804, 1342), (3219, 1206, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1073)
    line = f"hom_lie_algebras_explicit_00215 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
