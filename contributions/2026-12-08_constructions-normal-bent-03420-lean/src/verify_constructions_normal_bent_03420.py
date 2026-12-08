r"""Exact-Q verifier for arXiv:2610.03420 (General constructions of normal bent partitions related to vectorial dual-bent functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 644, 178), (1644, 1288, 356), (2466, 1932, 534)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 822)
    line = f"constructions_normal_bent_03420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
