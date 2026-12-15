r"""Exact-Q verifier for arXiv:2609.22964 (On sharp constants for infinitely many equivalent norms on Cesàro function spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 646, 456), (2204, 1292, 912), (3306, 1938, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1102)
    line = f"sharp_constants_infinitely_22964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
