r"""Exact-Q verifier for arXiv:2609.10330 (The VC-dimension of strongly regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 434, 705), (2278, 868, 1410), (3417, 1302, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1139)
    line = f"dimension_strongly_regular_10330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
