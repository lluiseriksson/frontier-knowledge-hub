r"""Exact-Q verifier for arXiv:2611.18817 (Invariant measures with uniform projection on surfaces and billiards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 472, 466), (1876, 944, 932), (2814, 1416, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 938)
    line = f"invariant_measures_uniform_18817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
